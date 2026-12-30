# Skill: build-bc2-toast-up

# build-bc2-toast-up

将官方 `BC2.JAR`（菠菜/我是你爹/傲舞薄加载器）构建为两个增强版本：
1. **BC2-toast.jar** - 新增 ToastBlocker 全局屏蔽"温馨提示:此接口免费"弹窗
2. **BC2-TOAST-UP.JAR** - 在 toast 版基础上修改下载地址（主 gh-proxy / 备用内网），保留 MD5 验证

## 背景与产物结构

| 产物 | 说明 |
|------|------|
| `BC2-toast.jar` | 原版 + ToastBlocker，屏蔽所有 Toast |
| `BC2-TOAST-UP.JAR` | toast 版 + 双通道下载地址（主 gh-proxy / 备用内网） |

最终 JAR 均包含 3 个条目：
```
classes.dex          (修改后)
assets/woshinidie.bin (原样保留)
META-INF/MANIFEST.MF (含 Dex-Location: classes.dex)
```

## 前置条件

- Java 17+ (已装：OpenJDK 17.0.19)
- 源文件齐备：
  - `E:\OpenClaw\jar\BC2.JAR` — 官方薄加载器
  - `E:\OpenClaw\assets\woshinidie.bin` — 原版 assets 资源
  - `E:\OpenClaw\META-INF\MANIFEST.MF` — 原版清单（含 `Dex-Location: classes.dex`）
- 本 skill 自带工具：
  - `tools\full_baksmali-2.5.2.jar`（反汇编）
  - `tools\full_smali-2.5.2.jar`（汇编）

## 完整构建流程

### 环境准备
```powershell
$skill = "E:\OpenClaw\.opencode\skills\build-bc2-toast-up"
$work  = "C:\Users\ADMINI~1\AppData\Local\Temp\opencode\bc2build"
Remove-Item -Recurse -Force $work -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force -Path "$work\smali","$work\out" | Out-Null
```

---

## 步骤 1：BC2.JAR → BC2-toast.jar（新增 ToastBlocker）

### 1.1 反汇编 BC2.JAR
```powershell
java -jar "$skill\tools\full_baksmali-2.5.2.jar" d -o "$work\smali" "E:\OpenClaw\jar\BC2.JAR"
```

### 1.2 新增 ToastBlocker 文件（2 个）

**文件 1：** `$work\smali\com\github\catvod\spider\ToastBlocker.smali`
```smali
.class public Lcom/github/catvod/spider/ToastBlocker;
.super Ljava/lang/Object;
.source "ToastBlocker.java"

.field private static blocked:Z
.field private static originalService:Ljava/lang/Object;

.method public constructor <init>()V
    .registers 1
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static block()V
    .registers 7
    :try_start_0
    const-class v0, Landroid/widget/Toast;
    const-string v1, "sService"
    invoke-virtual {v0, v1}, Ljava/lang/Class;->getDeclaredField(Ljava/lang/String;)Ljava/lang/reflect/Field;
    move-result-object v0
    const/4 v1, 0x1
    invoke-virtual {v0, v1}, Ljava/lang/reflect/Field;->setAccessible(Z)V
    const/4 v1, 0x0
    invoke-virtual {v0, v1}, Ljava/lang/reflect/Field;->get(Ljava/lang/Object;)Ljava/lang/Object;
    move-result-object v1
    sput-object v1, Lcom/github/catvod/spider/ToastBlocker;->originalService:Ljava/lang/Object;
    invoke-virtual {v0}, Ljava/lang/reflect/Field;->getType()Ljava/lang/Class;
    move-result-object v2
    invoke-virtual {v2}, Ljava/lang/Class;->getClassLoader()Ljava/lang/ClassLoader;
    move-result-object v3
    const/4 v4, 0x1
    new-array v5, v4, [Ljava/lang/Class;
    const/4 v6, 0x0
    aput-object v2, v5, v6
    new-instance v2, Lcom/github/catvod/spider/ToastBlocker$1;
    invoke-direct {v2}, Lcom/github/catvod/spider/ToastBlocker$1;-><init>()V
    invoke-static {v3, v5, v2}, Ljava/lang/reflect/Proxy;->newProxyInstance(Ljava/lang/ClassLoader;[Ljava/lang/Class;Ljava/lang/reflect/InvocationHandler;)Ljava/lang/Object;
    move-result-object v2
    const/4 v3, 0x0
    invoke-virtual {v0, v3, v2}, Ljava/lang/reflect/Field;->set(Ljava/lang/Object;Ljava/lang/Object;)V
    const/4 v0, 0x1
    sput-boolean v0, Lcom/github/catvod/spider/ToastBlocker;->blocked:Z
    :try_end_31
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_31} :catch_31
    :catch_31
    return-void
.end method

.method public static unblock()V
    .registers 4
    sget-boolean v0, Lcom/github/catvod/spider/ToastBlocker;->blocked:Z
    if-eqz v0, :cond_20
    sget-object v0, Lcom/github/catvod/spider/ToastBlocker;->originalService:Ljava/lang/Object;
    if-eqz v0, :cond_20
    :try_start_8
    const-class v0, Landroid/widget/Toast;
    const-string v1, "sService"
    invoke-virtual {v0, v1}, Ljava/lang/Class;->getDeclaredField(Ljava/lang/String;)Ljava/lang/reflect/Field;
    move-result-object v0
    const/4 v1, 0x1
    invoke-virtual {v0, v1}, Ljava/lang/reflect/Field;->setAccessible(Z)V
    sget-object v1, Lcom/github/catvod/spider/ToastBlocker;->originalService:Ljava/lang/Object;
    const/4 v2, 0x0
    invoke-virtual {v0, v2, v1}, Ljava/lang/reflect/Field;->set(Ljava/lang/Object;Ljava/lang/Object;)V
    :try_end_1a
    .catch Ljava/lang/Exception; {:try_start_8 .. :try_end_1a} :catch_1a
    :catch_1a
    const/4 v0, 0x0
    sput-boolean v0, Lcom/github/catvod/spider/ToastBlocker;->blocked:Z
    const/4 v0, 0x0
    sput-object v0, Lcom/github/catvod/spider/ToastBlocker;->originalService:Ljava/lang/Object;
    :cond_20
    return-void
.end method
```

**文件 2：** `$work\smali\com\github\catvod\spider\ToastBlocker$1.smali`
```smali
.class Lcom/github/catvod/spider/ToastBlocker$1;
.super Ljava/lang/Object;
.source "ToastBlocker.java"

.implements Ljava/lang/reflect/InvocationHandler;

.method constructor <init>()V
    .registers 1
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public invoke(Ljava/lang/Object;Ljava/lang/reflect/Method;[Ljava/lang/Object;)Ljava/lang/Object;
    .registers 6
    invoke-virtual {p2}, Ljava/lang/reflect/Method;->getName()Ljava/lang/String;
    move-result-object v0
    const-string v1, "enqueueToast"
    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v1
    if-eqz v1, :cond_e
    const/4 p1, 0x0
    return-object p1
    :cond_e
    const-string v1, "cancelToast"
    invoke-virtual {v1, v0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v0
    if-eqz v0, :cond_18
    const/4 p1, 0x0
    return-object p1
    :cond_18
    :try_start_18
    sget-object v0, Lcom/github/catvod/spider/ToastBlocker;->originalService:Ljava/lang/Object;
    invoke-virtual {p2, v0, p3}, Ljava/lang/reflect/Method;->invoke(Ljava/lang/Object;[Ljava/lang/Object;)Ljava/lang/Object;
    move-result-object p1
    :try_end_1e
    .catch Ljava/lang/Exception; {:try_start_18 .. :try_end_1e} :catch_1f
    return-object p1
    :catch_1f
    const/4 p1, 0x0
    return-object p1
.end method
```

### 1.3 修改 Init.smali 插入 ToastBlocker 调用

定位 `Init.smali` 中 `init(Context)` 方法（约第 2544 行），在存储 Application 后、调用 `get()` 前插入：

**原代码（约第 2542-2548 行）：**
```smali
.line 7
.line 8
iput-object v1, v0, Lcom/github/catvod/spider/Init;->l1lIl1l1IlIlIl1l1I:Landroid/app/Application;

.line 9
.line 10
invoke-static {}, Lcom/github/catvod/spider/Init;->get()Lcom/github/catvod/spider/Init;
```

**修改后：**
```smali
.line 7
.line 8
iput-object v1, v0, Lcom/github/catvod/spider/Init;->l1lIl1l1IlIlIl1l1I:Landroid/app/Application;

.line 9
invoke-static {}, Lcom/github/catvod/spider/ToastBlocker;->block()V

.line 10
invoke-static {}, Lcom/github/catvod/spider/Init;->get()Lcom/github/catvod/spider/Init;
```

### 1.4 汇编
```powershell
java -jar "$skill\tools\full_smali-2.5.2.jar" a -o "$work\out\classes.dex" "$work\smali"
```

### 1.5 打包 BC2-toast.jar
```powershell
Copy-Item "E:\OpenClaw\assets\woshinidie.bin" "$work\out\assets\woshinidie.bin"
Copy-Item "E:\OpenClaw\META-INF\MANIFEST.MF" "$work\out\META-INF\"
Compress-Archive -Path "$work\out\classes.dex","$work\out\assets\woshinidie.bin","$work\out\META-INF" -DestinationPath "E:\OpenClaw\jar\BC2-toast.jar" -Force
```

---

## 步骤 2：BC2-toast.jar → BC2-TOAST-UP.JAR（修改下载地址）

### 2.1 反汇编 BC2-toast.jar
```powershell
$work2 = "C:\Users\ADMINI~1\AppData\Local\Temp\opencode\bc2_toast_up"
Remove-Item -Recurse -Force $work2 -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force -Path "$work2\smali","$work2\out" | Out-Null

# 解压 BC2-toast.jar 获取 classes.dex 并反汇编
cd $work2
jar xf "E:\OpenClaw\jar\BC2-toast.jar"
java -jar "$skill\tools\full_baksmali-2.5.2.jar" d -o "$work2\smali" "$work2\classes.dex"
```

### 2.2 修改下载地址（2 处）

**文件：** `$work2\smali\com\github\catvod\spider\merge\l1lIl1l1IlIlIl1l1I\l1l1I1l1l1l1Il1Il1.smali`

| 行号 | 字段 | 原值 | 新值 |
|------|------|------|------|
| 252 | 主 Base URL | `https://9763.kstore.vip/` | `https://gh-proxy.com/https://raw.githubusercontent.com/shifeiquan520/shifeiquan/refs/heads/main/aowu/` |
| 326 | 备用 Base URL | `http://xn--nsr30bl8nb2kyt7a8vs.top/files/` | `http://59.60.4.246:18083/chfs/shared/tvbox/` |

**逻辑说明**：代码将 `"woshinidie.jar"` 去掉 `.jar` 后缀得 `"woshinidie"`，拼接到 Base URL 后形成完整 JSON 下载地址：
- 主：`https://gh-proxy.com/.../aowu/woshinidie`
- 备用：`http://59.60.4.246:18083/chfs/shared/tvbox/woshinidie`

### 2.3 汇编
```powershell
java -jar "$skill\tools\full_smali-2.5.2.jar" a -o "$work2\out\classes.dex" "$work2\smali"
```

### 2.4 打包 BC2-TOAST-UP.JAR
```powershell
cd $work2\out
jar xf "E:\OpenClaw\jar\BC2-toast.jar" assets/woshinidie.bin META-INF/MANIFEST.MF
jar cfm "E:\OpenClaw\jar\BC2-TOAST-UP.JAR" META-INF/MANIFEST.MF classes.dex assets/woshinidie.bin
```

---

## 验收清单

| 检查项 | 预期结果 |
|--------|----------|
| JAR 结构 | `classes.dex` + `assets/woshinidie.bin` + `META-INF/MANIFEST.MF` |
| MANIFEST | 含 `Dex-Location: classes.dex` |
| 反编译验证 | `ToastBlocker.smali`、`ToastBlocker$1.smali` 存在 |
| Init.smali | `init(Context)` 中含 `ToastBlocker.block()` 调用 |
| 主 URL | `https://gh-proxy.com/.../aowu/` |
| 备用 URL | `http://59.60.4.246:18083/chfs/shared/tvbox/` |
| 运行测试 | 启动无"温馨提示"Toast、双通道下载正常、MD5 验证保留 |

---

## 关键技术点总结

### ToastBlocker 原理
- 反射获取 `android.widget.Toast.sService` 私有静态字段
- 用 `Proxy.newProxyInstance` 创建动态代理替换原服务
- `InvocationHandler.invoke()` 拦截 `enqueueToast`/`cancelToast` 返回 null
- 其他方法委托给原服务，实现全局 Toast 屏蔽

### URL 拼接逻辑
```smali
const-string v4, "woshinidie.jar"
const-string v3, ".jar"
const-string v2, ""
invoke-virtual {v4, v3, v2}, Ljava/lang/String;->replace  # → "woshinidie"
# BaseURL + "woshinidie" = 最终 JSON 请求地址
```

### OkHttpClient 配置（BC2-toast 中已包含）
- `connectTimeout(5, SECONDS)`
- `readTimeout(15, SECONDS)`
- `writeTimeout(15, SECONDS)`
- `ConnectionSpec.CLEARTEXT` 支持 HTTP 明文流量（仅下载 client 生效）

---

## 常见问题

| 问题 | 解决方案 |
|------|----------|
| 汇编报错 "label not placed" | 检查 try-catch 块中引用的标签是否都已定义 |
| 标签重复 | 确保 `:goto_xx`、`:cond_xx` 等标签在方法内唯一 |
| JAR 运行转圈 | 检查 OkHttpClient 是否应用了超时配置（见 Il1I1Il1lIlIlIlIl1.smali） |
| HTTP 明文失败 | 确认 OkHttpClient.Builder 添加了 `connectionSpecs([CLEARTEXT])` |

---

## 目录结构
```
build-bc2-toast-up/
├── SKILL.md
├── tools/
│   ├── full_baksmali-2.5.2.jar
│   └── full_smali-2.5.2.jar
└── reference/
    └── spider/
        ├── ToastBlocker.smali
        ├── ToastBlocker$1.smali
        └── Init.smali.patch  (或完整 Init.smali)
```

---

## 使用方法

```powershell
# 一键执行完整构建（需根据实际路径调整）
$skill = "E:\OpenClaw\.opencode\skills\build-bc2-toast-up"
# ... 执行上述步骤 1.1-1.5 得到 BC2-toast.jar
# ... 执行上述步骤 2.1-2.6 得到 BC2-TOAST-UP.JAR
```

## 输出文件位置
- `E:\OpenClaw\jar\BC2-toast.jar`
- `E:\OpenClaw\jar\BC2-TOAST-UP.JAR`