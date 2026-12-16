# -*- coding: utf-8 -*-
"""
鸣泉专线 - 完整版：homeContent 取真实分类、请求带调试日志、异常不再全吞
api: "./lib/mtq.py"
"""
import sys, json, time, uuid, random, base64, requests

try:
    from base.spider import Spider
except ImportError:
    class Spider:
        pass

class Spider(Spider):
    def getName(self): return "鸣泉专线"
    def init(self, extend=""): pass
    def isVideoFormat(self, url): return False
    def manualVideoCheck(self): return False
    def destroy(self): pass
    def close(self): self.destroy()
    def action(self, action): pass
    def localProxy(self, param): return [200, "video/MP2T", b"", ""]

    HOST = "http://172.247.46.34:12345/nmtq.php"
    PUB = """-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAsTLKMTqXLYZwkLLTiW9K
NDt23VN0it5fKF2kRC3xYyED51F8LFNOclCQ+VrPySoNRZjTsWTHaOX3y+12xQgp
aXALCMk+MY49Ak9/5o4BoUQnIxHOoOGo/cjyA7n3SZ/h+7nsw1RkZNAzzHqnjJlJ
gI4/LCtHRBxj+1gaiA96FbRNJnnI62xXdJDcY0GnEwvV/0489mB+zGQcD1rF1CUj
GmP5QMIkK0iCUr/174vgxiGrGGA5ikJbskt01Pqoy1wx3u8Fz7ugxH74f6w9PMsZ
zOHBQnKq+Rn8fAf9Tn16ExQq7yMDrSlGTVkwT06b0425/TfI/OsEaGKOt99C8nPl
wwIDAQAB
-----END PUBLIC KEY-----"""
    KEYS = ["ed5fdsgucxumegqa", "ed5fdsgucxumegqa"]
    MD5 = "e19d86d532651e31faddf2af4af2d539"
    SHA1 = "9a14d317205446ff5fd5fdb986c0057d236f2f9ff06f94d87b439f3a3ed99d52e68ec7aa24fbf82b6522c1dc2b69caf97fec019dda780359ff37472a755a6aad4661b7c495afe7cdf37ffebbfa331ee5ccede4aaf9595aa952efd02dee3b0a85f2c1adf2fd3d371fbbf0c19dc469b258acd6037b590b6b510a8b1c23a8ecb7f9ad1123c1e6a59d0e9ee51875fa16db04212e122a256ac846e5c8e6a0f317a282aab21dcdbf3861107f4f195d0bccd0ffbad22e5929667082462da4326845cff1a96f8b93fe6d7d9596286f1aee5ef4344844efd0a27855d2a3dd9e6465807198b87bb8c8fa6221941e02ec96623314ae1061a201a77cabbfbb09316680096066209f20ef4080e23caf71e5b269004a6b1e66fcf7c3d3952796b947573f073c55b0998ba2317209eef75551f22569ea399e2c2ba0bbe76156505073f66ace13811e54df4e901968a039d8bd8cac1986162f9707b60bfb76c6dbc56471abfaa10b0a4e1e0f856f578c6c75cbd4573bf7d3bd440afe83e82ad0f6fcf5270bec574eff4b90828c5f604836e61c2617c9fd77191884b6989e07ddb1755ab739521a37841e2627bd981950e43a7b0bc9131769e9573db86ce2f3b1b0868621f63f53691b4b407f04e1de6755d709c808195857ca1c391e0b9c97a583d0e235a5d9a7f2990603acb84d5fae393fbfd195c8696ea8d88f156042150c48d27ea3938d45e986f9cd39721c77bbccabb7897fddb05d65df3360d33edb0a4028e4945362d86e2049496629b8654a1c4aed4962325b984fafb3deab7f412d4b53508d4337f524631269209657b6dcce47606fe4b06d6ec960182af9e6e329cf966063e51e44c04d899a0fde588acc8238640c3d3421d253b414ae341ccc5105c49610cc2b17279dc44a393065e29e47d79d0da3a48fc653e98ae8a8ed621f41d1946bc8d614fc32635adef6e57804b2553ed50f402bbb7be223edf58246aef9be9023f47ee9bc8a9f16c25975c81650a43fa84e4c7c98350afc1108d89dc49e31e4cd557e79d44976244eb738bec80c0ee83e3958f8ab262845458d5587678b848f3ec5c5ca6f52b546f3eda3a61149559659b01905dc653faf3890e8306e7efa7cdf81957e343f86c6d2ee09586e274f8a0e3927c3343e53184da58abaef88fd26eba38e2a9cbbaaff8eec35cd5bc8d3101b317d29dc"
    PKG = "com.aimiaozai.app.mtqa"
    VERSION = "2.0.3"
    ABID = "9a14d317205446ff5fd5fdb986c0057d236f2f9ff06f94d87b439f3a3ed99d52e68ec7aa24fbf82b6522c1dc2b69caf97fec019dda780359ff37472a755a6aad4661b7c495afe7cdf37ffebbfa331ee5ccede4aaf9595aa952efd02dee3b0a85f2c1adf2fd3d371fbbf0c19dc469b258acd6037b590b6b510a8b1c23a8ecb7f9ad1123c1e6a59d0e9ee51875fa16db04212e122a256ac846e5c8e6a0f317a282aab21dcdbf3861107f4f195d0bccd0ffbad22e5929667082462da4326845cff1a96f8b93fe6d7d9596286f1aee5ef4344844efd0a27855d2a3dd9e6465807198b87bb8c8fa6221941e02ec96623314ae1061a201a77cabbfbb09316680096066209f20ef4080e23caf71e5b269004a6b1e66fcf7c3d3952796b947573f073c55b0998ba2317209eef75551f22569ea399e2c2ba0bbe76156505073f66ace13811e54df4e901968a039d8bd8cac1986162f9707b60bfb76c6dbc56471abfaa10b0a4e1e0f856f578c6c75cbd4573bf7d3bd440afe83e82ad0f6fcf5270bec574eff4b90828c5f604836e61c2617c9fd77191884b6989e07ddb1755ab739521a37841e2627bd981950e43a7b0bc9131769e9573db86ce2f3b1b0868621f63f53691b4b407f04e1de6755d709c808195857ca1c391e0b9c97a583d0e235a5d9a7f2990603acb84d5fae393fbfd195c8696ea8d88f156042150c48d27ea3938d45e986f9cd39721c77bbccabb7897fddb05d65df3360d33edb0a4028e4945362d86e2049496629b8654a1c4aed4962325b984fafb3deab7f412d4b53508d4337f524631269209657b6dcce47606fe4b06d6ec960182af9e6e329cf966063e51e44c04d899a0fde588acc8238640c3d3421d253b414ae341ccc5105c49610cc2b17279dc44a393065e29e47d79d0da3a48fc653e98ae8a8ed621f41d1946bc8d614fc32635adef6e57804b2553ed50f402bbb7be223edf58246aef9be9023f47ee9bc8a9f16c25975c81650a43fa84e4c7c98350afc1108d89dc49e31e4cd557e79d44976244eb738bec80c0ee83e3958f8ab262845458d5587678b848f3ec5c5ca6f52b546f3eda3a61149559659b01905dc653faf3890e8306e7efa7cdf81957e343f86c6d2ee09586e274f8a0e3927c3343e53184da58abaef88fd26eba38e2a9cbbaaff8eec35cd5bc8d3101b317d29dc"
    APPNAME = "%E6%A9%98%E6%B1%81"
    V_APP = "103"
    CIPHER_KEY = "ed5fdsgucxumegqa"
    _pub_key = None
    _e = None

    def _lazy_crypto(self):
        if self._pub_key is None:
            from Crypto.PublicKey import RSA
            from Crypto.Cipher import PKCS1_v1_5
            self._RSA = RSA
            self._PKCS1 = PKCS1_v1_5
            self._pub_key = RSA.import_key(self.PUB)
        if self._e is None:
            from Crypto.Cipher import AES
            from Crypto.Util.Padding import pad
            raw = self.MD5 + "######" + self.SHA1 + "~~~~~~" + self.PKG + ">>>+++" + self.V_APP
            ct = AES.new(self.KEYS[0].encode(), AES.MODE_ECB).encrypt(pad(raw.encode(), 16))
            b64 = base64.b64encode(ct).decode().upper()
            self._e = b64[:16] + b64[-16:]
            self._AES = AES
            self._pad = pad

    def _rand(self, n=16):
        cs = "1234567890ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
        return ''.join(random.choice(cs) for _ in range(n-1)) + "="

    def _build_headers(self, payload):
        self._lazy_crypto()
        ts = int(time.time() * 1000)
        rnd = self._rand()
        sig = base64.b64encode(self._PKCS1.new(self._pub_key).encrypt(f"{ts}{rnd}{self.V_APP}".encode())).decode()
        raw = self._AES.new(self.KEYS[1].encode(), self._AES.MODE_ECB).encrypt(self._pad(f"{ts}{rnd}".encode(), 16))
        payload.update({"sig": sig, "random_str": rnd, "timestamp": ts, "sig2": raw[:8].hex(), "sig3": raw[8:].hex()})
        ct = self._AES.new(self.CIPHER_KEY.encode(), self._AES.MODE_CBC, self.CIPHER_KEY.encode()).encrypt(self._pad(json.dumps(payload, separators=(',', ':')), 16))
        return {"User-Agent": "okhttp/3.12.1", "Content-Type": "application/x-protobuf", "publicParams": json.dumps({"paramsData": ct.hex()})}

    def _dev(self):
        uid = uuid.uuid4().hex.upper()
        return {"country": "CN", "vName": self.VERSION, "cpuId": "MT6893Z%2FCZA", "young": 0, "facturer": "HUAWEI", "pkg": self.PKG, "uuid": uid, "resolution": "1080x2272", "mac": "02%3A00%3A00%3A00%3A00%3A00", "abid": self.ABID, "model": "LDPlayer", "plat": "android", "udid": uid, "dpi": "440", "net": "1", "lang": "zh", "brand": "HUAWEI", "density": "2.75", "appName": self.APPNAME, "cpu": "arm64-v8a", "chid": "10000", "carrier": "%E7%A7%BB%E5%8A%A8", "_vOsCode": "25", "vOs": "7.1.2", "v": 1, "tenantId": "", "vApp": self.V_APP, "device": 0, "androidID": "0123456789abcdef"}

    def _req(self, ep, payload, desc=""):
        try:
            url = self.HOST + ep
            h = self._build_headers(payload)
            r = requests.post(url, headers=h, data=b"", timeout=10, verify=False)
            print(f"[鸣泉专线] {desc} {ep} status={r.status_code} ct={r.headers.get('Content-Type')}", file=sys.stderr)
            if r.status_code == 200:
                ct = r.headers.get('Content-Type', '').lower()
                if 'json' in ct:
                    data = r.json()
                    print(f"[鸣泉专线] {desc} response keys={list(data.keys()) if isinstance(data, dict) else 'non-dict'}", file=sys.stderr)
                    return data
                else:
                    print(f"[鸣泉专线] {desc} non-json response len={len(r.content)}", file=sys.stderr)
                    return r.content
        except Exception as e:
            print(f"[鸣泉专线] {desc} {ep} ERROR: {e}", file=sys.stderr)
        return {}

    def homeContent(self, filter):
        p = self._dev()
        p["orderBy"] = "type_id"
        data = self._req("/api/v3/drama/getCategory", p, "homeContent/getCategory")
        classes = []
        if isinstance(data, dict):
            for key in ("data", "list", "categories", "types"):
                if key in data and isinstance(data[key], list):
                    for item in data[key]:
                        if isinstance(item, dict):
                            tid = str(item.get("type_id") or item.get("id") or item.get("tid") or "")
                            tname = item.get("type_name") or item.get("name") or item.get("title") or ""
                            if tid and tname:
                                classes.append({"type_id": tid, "type_name": tname})
                    if classes:
                        break
        if not classes:
            classes = [{"type_id": "20", "type_name": "电影"}, {"type_id": "30", "type_name": "电视剧"}]
        return {"class": classes, "filters": {}}

    def homeVideoContent(self):
        return {"list": []}

    def categoryContent(self, tid, pg, filter, extend):
        p = self._dev()
        p.update({"pagesize": "21", "typeId1": tid, "page": pg,
                  "vodOrderBy": (extend or {}).get("extend_sort", "最新"),
                  "vodArea": (extend or {}).get("area", ""),
                  "vodLang": (extend or {}).get("lang", ""),
                  "vodClass": (extend or {}).get("class", ""),
                  "vodYear": (extend or {}).get("year", "")})
        data = self._req("/api/proto/v5/drama/category", p, f"categoryContent[tid={tid},pg={pg}]")
        videos = []
        if isinstance(data, dict):
            for key in ("data", "list", "videos", "items"):
                if key in data and isinstance(data[key], list):
                    videos = data[key]
                    break
        return {"list": videos, "page": int(pg), "pagecount": 1, "limit": 21, "total": len(videos)}

    def detailContent(self, ids):
        p = self._dev()
        p["id"] = ids[0] if ids else ""
        data = self._req("/api/proto/v5/drama/getDetail", p, f"detailContent[id={p['id']}]")
        videos = []
        if isinstance(data, dict):
            for key in ("data", "list", "info", "detail"):
                if key in data:
                    val = data[key]
                    if isinstance(val, list):
                        videos = val
                    elif isinstance(val, dict):
                        videos = [val]
                    break
        return {"list": videos}

    def searchContent(self, key, quick, pg="1"):
        p = self._dev()
        p.update({"searchKeys": key, "page": pg, "pagesize": "21"})
        data = self._req("/api/proto/v5/drama/search", p, f"searchContent[key={key},pg={pg}]")
        videos = []
        if isinstance(data, dict):
            for k in ("data", "list", "videos", "items"):
                if k in data and isinstance(data[k], list):
                    videos = data[k]
                    break
        return {"list": videos, "page": int(pg), "pagecount": 1, "limit": 21, "total": len(videos)}

    def playerContent(self, flag, id, vipFlags):
        if any(id.lower().endswith(e) for e in (".mp4",".m3u8",".flv",".mkv",".avi",".ts",".mov",".mpd",".m4a",".wmv")):
            return {"parse": 0, "url": id, "header": ""}
        try:
            info = json.loads(base64.b64decode(id).decode())
            p = self._dev()
            if info.get("vodPlayFrom"): p["vodPlayFrom"] = info["vodPlayFrom"]
            if info.get("playUrl"): p["playUrl"] = info["playUrl"]
            self._req("/api/proto/v5/videoUsableUrl", p, f"playerContent[id={id}]")
        except Exception as e:
            print(f"[鸣泉专线] playerContent ERROR: {e}", file=sys.stderr)
        return {"parse": 0, "url": "", "header": ""}
