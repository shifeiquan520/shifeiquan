# -*- coding: utf-8 -*-
"""
衔梦专线 - 完整版：homeContent 取真实分类、请求带调试日志、异常不再全吞
api: "./lib/xnm.py"
"""
import sys, json, time, uuid, random, base64, requests

try:
    from base.spider import Spider
except ImportError:
    class Spider:
        pass

class Spider(Spider):
    def getName(self): return "衔梦专线"
    def init(self, extend=""): pass
    def isVideoFormat(self, url): return False
    def manualVideoCheck(self): return False
    def destroy(self): pass
    def close(self): self.destroy()
    def action(self, action): pass
    def localProxy(self, param): return [200, "video/MP2T", b"", ""]

    HOST = "http://198.16.32.138:12345/nxnm.php"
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
    MD5 = "4d75afc680fb4d023ab0b6be9198370f"
    SHA1 = "9a14d31720573dd20a48cd21ef25b23a0ed5a0b1"
    PKG = "com.jinrisyxj.measure.xnmd"
    VERSION = "2.1.8"
    ABID = "9a14d31720573dd20a48cd21ef25b23a0ed5a0b1d0a773c06e6ea52311eb9425f65df638a570f2b53814de894e4c026e25509c8d150dac7ffd7ae0f1e456ad70bcf86253aa1b6ab46283a022fb212e34ffc98c50ed588d71ba7b166f0db0ffadb172e0f5f08acba18064240d2f7247bdc6e2feb266f243e3d1d1522ff7154d19f9eb2981034ed443339f403346f3ff75cafd23fe94ec1d54b428a09a551067ffc2f98368e64a1178fa128346f410e2eefb642901789723c376d22aad122ac80fe6b0d6357e2befed2dda53a87ef562bbd5b8fa9879fa5e97483762e70298e0e563fdf969e76515551c2b939fb9700f3c1e5ec999ddc44d29459e64ec2987c30268664a55bdc0784c6cb70851a1e7f3f3ab714f2b8e38450b61daf5daecbffd0519fcdf21b5e152b0e816abab12240bca1ab7e161d7d1d23bb1aaf3597d90d99bc4d474fb64af9eeb89a4be517fa74f7d77c04b7e699e9ac292fe42f015bb9ed5d456d3db6318b93a92dc07e39f3f98d2b99c3dc16c161a5ba14fc7ca62482c283c5dd0d1f5493f33dfd6434e0399a08c03b2d9bad6460ec78350cf3e16f20239feed68df15e01882678219ae8a45f263aac94044263c3813f4c7b739a64019db63632e60634dd57a2d1d2a1904c2ec31ce7fea95411e35bdb99636be9ed32a0e074e58b098120e2bc4063b697697c408fc85e36b6f9ca44fdc7ec0cf70673b9c0539e696d15541216aae287431204a376241b4a1cfd36e484ae294b8a507298f6eb4e6c7a2b3d8e3dade0130c3e774ff952f587ffcb240bf861858059116095612e4f52c82bac355cf58668099ea150d50cd9fdab7e5ea08ebe3e1335c42496a80ac39d668b22ba5182698d125b8b3311e37d0bc8335beb60defddf92ad20715b4fed88bd3d617d7dc67ac8ab03bf13f26b907291d4c382275efae0ef592445caf1f568450cfab9b8ec8945356f7f0e6d4bd110376072827b356ba3feea5216808d64a68a261e296b09e44f430f94abe8f699853ebc0af632cbd3bdcf3367f165fbc70f8a0aa0926b1f4ba1c5812cd7a745c9a340a903630ae5bc59e7a26d752abd35e0e06a5c52b742f9b081d8bc9b8d676e60af3f755d6b5347eb61196f84ca36c333cc9686bf1ef0ec231cbb3364af6f913b9a429a3957414fddd2a2926a942f876710917321586257ed246b29192"
    APPNAME = "%E6%A9%98%E6%B1%81"
    V_APP = "118"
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
            print(f"[衔梦专线] {desc} {ep} status={r.status_code} ct={r.headers.get('Content-Type')}", file=sys.stderr)
            if r.status_code == 200:
                ct = r.headers.get('Content-Type', '').lower()
                if 'json' in ct:
                    data = r.json()
                    print(f"[衔梦专线] {desc} response keys={list(data.keys()) if isinstance(data, dict) else 'non-dict'}", file=sys.stderr)
                    return data
                else:
                    print(f"[衔梦专线] {desc} non-json response len={len(r.content)}", file=sys.stderr)
                    return r.content
        except Exception as e:
            print(f"[衔梦专线] {desc} {ep} ERROR: {e}", file=sys.stderr)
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
            print(f"[衔梦专线] playerContent ERROR: {e}", file=sys.stderr)
        return {"parse": 0, "url": "", "header": ""}
