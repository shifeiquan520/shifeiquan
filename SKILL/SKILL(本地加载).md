---
name: fix-bc-jar
description: 诊断与修复 BC 系列播放源 jar 加载失败（影视仓/TVBox 提示加载失败或无数据）。适用于用户提到"jar失效"、"加载不了"、"bc2-local-final"、"bc2-toast"、"jar不能加载"、"源没数据"、"检查jar地址"等场景。包含：反汇编诊断流程、两大已知病根（assets/ 路径错位、loadNativeLibs 双 ABI 崩溃）与修复命令、远程更新链路测试、验证清单。
---

# fix-bc-jar

诊断与修复 `E:\OpenClaw\jar\` 下的 BC 系列 jar（`bc2-toast.jar`、`bc2-local-final.jar`、`bc2.jar`）
在影视仓/TVBox 中加载失败的问题。经验来自 2026-12 实战修复 bc2-local-final.jar。

## 已知 jar 清单（2026-12-30 实测状态）

| jar | 大小 | 类型 | 状态 |
|---|---|---|---|
| `bc2-toast.jar` | ~23KB | **远程更新版**：dex 从 kstore.vip 拉配置 → 网易 CDN 下载真身 | ✅ 链路正常 |
| `bc2-local-final.jar` | ~3.9MB | **本地内置版**：amns + v7/v8 so 全内置，零远程依赖 | ✅ 已修复（见病根） |
| `bc2.jar` | ~22KB | 同 toast 的早期版 | 未验证 |
| `xyq.jar` | ~500KB | 其它源 | - |

## 正确的 jar 结构（本地内置版）

```
bc2-local-final.jar
├── META-INF/MANIFEST.MF      ← 必须含 Dex-Location: classes.dex
├── classes.dex               ← 必须是"正确 init 逻辑"的 dex（见病根2）
├── aowunnn.amns              ← 根路径！3,813,005 B
├── awdm-v7.so                ← 根路径！106,752 B
├── awdm-v8.so                ← 根路径！186,368 B
└── woshinidie.jar            ← 根路径！137 B stub
```

**铁律：资源必须放 jar 根路径，不能放 assets/ 子目录**（见病根1）。

## 诊断流程（按顺序执行）

### 1. 列出 jar 条目，核对结构

```powershell
Add-Type -AssemblyName System.IO.Compression.FileSystem
$zip = [System.IO.Compression.ZipFile]::OpenRead("E:\OpenClaw\jar\<目标>.jar")
$zip.Entries | Select-Object FullName, Length | Format-Table -AutoSize
$zip.Dispose()
```

对照上表检查：条目是否齐全、是否多出 `assets/` 前缀、MANIFEST 是否含 `Dex-Location: classes.dex`。

### 2. 反汇编 dex，看 Init.init() 逻辑

```powershell
$work = "C:\Users\Administrator\AppData\Local\Temp\opencode\bcfix"
java -jar "E:\OpenClaw\.opencode\skills\build-bc-jar\tools\full_baksmali-2.5.2.jar" d -o "$work\smali" "<解出的classes.dex>"
```

重点看 `com\github\catvod\spider\Init.smali` 的 `init(Landroid/content/Context;)V`：

**✅ 正确逻辑（toast 版，直接可用）**：
```
get() → 存 Application → ToastBlocker.block()
→ l1l1I1l1l1l1Il1Il1;->l1IlIlIlIl1l1l1I1I("aowunnn.amns")  读amns流
→ NativeAmns;->getLoader(ctx, amns流)   ← so由NativeAmns静态块按CPU_ABI自选加载
→ 存 DexClassLoader → return
```

**❌ 缺陷逻辑（含 loadNativeLibs，真机必崩）**：
```
... → Init;->loadNativeLibs(ctx)   ← 多出来的这个方法会 v7+v8 双 System.load
```

同时确认 `NativeAmns.smali` 静态块：按 `Build.CPU_ABI` 含 `"64"` 选 `awdm-v8.so` 否则 `awdm-v7.so`，
从 ClassLoader 读资源 → 复制到 `cache/.aowuc<随机>` → `System.load`。这是 so 的唯一正确加载点。

### 3. 模拟 dex 的资源查找（验证路径匹配）

```powershell
$zip = [System.IO.Compression.ZipFile]::OpenRead("E:\OpenClaw\jar\<目标>.jar")
foreach ($n in @("aowunnn.amns","awdm-v7.so","awdm-v8.so")) {
  $e = $zip.Entries | Where-Object { $_.FullName -eq $n }
  if ($e) { "命中: $n ($($e.Length) B)" } else { "缺失: $n  ← 会抛 IOException" }
}
$zip.Dispose()
```

### 4. 远程链路测试（仅远程版 jar 需要）

bc2-toast.jar 内嵌两个配置端点（从 smali 中 `const-string` 提取）：
- 主：`https://9763.kstore.vip/woshinidie` → 返回 `{"md5": "...", "url": "https://nos.netease.com/....png"}`
- 备：`http://xn--nsr30b.cc/files/woshinidie`（两站返回内容一致）

```powershell
# 配置端点（应 200 且 <1s）
curl.exe -s -o NUL -w "HTTP:%{http_code} 总:%{time_total}s" -A "Mozilla/5.0" "https://9763.kstore.vip/woshinidie"
# 真身下载 + MD5 与配置比对（伪装 .png 的 2.7MB 文件）
curl.exe -s -L -o "$env:TEMP\w.jar" -w "HTTP:%{http_code} 大小:%{size_download}B 速度:%{speed_download}B/s" "https://nos.netease.com/..."
(Get-FileHash "$env:TEMP\w.jar" -Algorithm MD5).Hash.ToLower()   # 应等于配置里的 md5
```

## 两大病根与修复命令

### 病根1：资源在 assets/ 子目录（dex 按根路径查找）

现象：`init()` 抛 `IOException("Failed to load aowunnn.amns from resources")`。

修复：把 assets/ 下条目移到根路径。

```powershell
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem
$jar = "E:\OpenClaw\jar\bc2-local-final.jar"
$tmp = "C:\Users\Administrator\AppData\Local\Temp\opencode\bcfix"
# 第一步：提取并删除 assets/ 条目
$zip = [System.IO.Compression.ZipFile]::Open($jar, "Update")
foreach ($e in @("assets/aowunnn.amns","assets/awdm-v7.so","assets/awdm-v8.so","assets/woshinidie.jar")) {
  $en = $zip.GetEntry($e)
  if ($en) { [System.IO.Compression.ZipFileExtensions]::ExtractToFile($en, "$tmp\$(Split-Path ($e -replace '^assets/','') -Leaf)", $true); $en.Delete() }
}
$zip.Dispose()
# 第二步：以根路径名加回
$zip = [System.IO.Compression.ZipFile]::Open($jar, "Update")
foreach ($f in Get-ChildItem $tmp -File) {
  [System.IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zip, $f.FullName, $f.Name, [System.IO.Compression.CompressionLevel]::Optimal) | Out-Null
}
$zip.Dispose()
```

注意：.NET Update 模式重打包后的 zip，用 python `zipfile.testzip()` 复核一遍（返回 None 即合法）。

### 病根2：dex 含缺陷 loadNativeLibs（双 ABI so 全 System.load → UnsatisfiedLinkError）

现象：真机上 32 位 ELF 被装进 64 位进程（或反之），App 崩溃、源加载失败。
诊断：`Init.smali` 的 init() 里出现 `invoke-static {p0}, ...Init;->loadNativeLibs(...)`。

修复（最稳）：**用 toast 版的 classes.dex 整体替换**（其 init 逻辑已验证正确，
且 NativeAmns clinit 自己按 ABI 只 load 一个 so，不依赖 Init.loadNativeLibs/copyToFile）：

```powershell
# toast jar 里解出 classes.dex 后：
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem
$zip = [System.IO.Compression.ZipFile]::Open("E:\OpenClaw\jar\bc2-local-final.jar", "Update")
($zip.GetEntry("classes.dex")).Delete()
[System.IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zip, "<toast版classes.dex路径>", "classes.dex", [System.IO.Compression.CompressionLevel]::Optimal) | Out-Null
$zip.Dispose()
```

两版 dex 仅有 2 个类不同（`Init.smali`、`merge\...\l1l1I1l1l1l1Il1Il1.smali`），其余 100+ 类
（含全部 *Amns 源、NativeAmns、ToastBlocker、DexNative）完全一致，可安全互换。

## 修复后验证清单

1. 条目齐全且全在根路径：`classes.dex`、`aowunnn.amns`、`awdm-v7.so`、`awdm-v8.so`、`woshinidie.jar`、`META-INF/MANIFEST.MF`。
2. `MANIFEST.MF` 含 `Dex-Location: classes.dex`。
3. 模拟 getResourceAsStream 三项全部命中（见诊断第3步）。
4. dex 中 init() **不含** `loadNativeLibs` 调用。
5. 资源 MD5 与构建源文件一致（aowunnn.amns 对比 `E:\OpenClaw\jar\bc\aowunnn.amns`）。

## 真机注意事项（极其重要，容易误判"没修好"）

影视仓/TVBox **按 URL 缓存 jar**，换 jar 后必须：

1. App 内清除缓存（或系统设置里清除应用数据）；
2. 完全杀掉 App 进程重开；
3. 仍不行时给 jar 路径加查询参数绕过缓存：`./jar/bc2-local-final.jar?v=2`。

不做这三步，旧坏 jar 会一直被使用，让人误以为修复无效。
