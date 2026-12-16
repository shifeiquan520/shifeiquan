# -*- coding: utf-8 -*-
"""
衔梦专线 - TVBox 原生 Spider (修复版：homeContent 无网络、请求带超时兜底)
api: "./lib/xnm.py"
"""

import sys
import base64
import hashlib
import json
import random
import time
import uuid
import traceback
from Crypto.Cipher import AES
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
from Crypto.Util.Padding import pad

try:
    from base.spider import Spider as BaseSpider
    _HAS_BASE = True
except ImportError:
    _HAS_BASE = False
    import requests as _rq
    class BaseSpider:
        def fetch(self, url, headers=None, **kw):
            timeout = kw.pop('timeout', 10)
            data = kw.pop('data', None)
            if data is not None:
                return _rq.post(url, headers=headers, data=data, timeout=timeout, verify=False, **kw)
            return _rq.get(url, headers=headers, timeout=timeout, verify=False, **kw)

class Spider(BaseSpider):
    def getName(self):
        return "衔梦专线"

    def init(self, extend=""):
        self._init_crypto()
        self._log("init done")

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
    _e = None

    def _log(self, msg):
        try:
            print(f"[衔梦专线] {msg}")
        except:
            pass

    def _init_crypto(self):
        if self._e is None:
            raw = self.MD5 + "######" + self.SHA1 + "~~~~~~" + self.PKG + ">>>+++" + self.V_APP
            cipher = AES.new(self.KEYS[0].encode(), AES.MODE_ECB)
            ct = cipher.encrypt(pad(raw.encode(), 16))
            b64 = base64.b64encode(ct).decode().upper()
            self._e = b64[:16] + b64[-16:]

    def _random_str(self, n=16):
        chars = "1234567890ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
        return ''.join(random.choice(chars) for _ in range(n-1)) + "="

    def _rsa_sign(self, data):
        key = RSA.import_key(self.PUB)
        cipher = PKCS1_v1_5.new(key)
        return base64.b64encode(cipher.encrypt(data.encode())).decode()

    def _aes_ecb_enc(self, data, key):
        cipher = AES.new(key.encode(), AES.MODE_ECB)
        return cipher.encrypt(pad(data.encode(), 16))

    def _aes_cbc_enc(self, data, key, iv):
        cipher = AES.new(key.encode(), AES.MODE_CBC, iv.encode())
        return cipher.encrypt(pad(data.encode(), 16))

    def _build_headers(self, payload):
        self._init_crypto()
        ts = int(time.time() * 1000)
        rnd = self._random_str(16)
        sig = self._rsa_sign(str(ts) + rnd + self.V_APP)
        sig_raw = self._aes_ecb_enc(str(ts) + rnd, self.KEYS[1])
        sig2 = sig_raw[:8].hex()
        sig3 = sig_raw[8:].hex()
        payload.update({"sig": sig, "random_str": rnd, "timestamp": ts, "sig2": sig2, "sig3": sig3})
        payload_str = json.dumps(payload, separators=(',', ':'))
        ct = self._aes_cbc_enc(payload_str, self.CIPHER_KEY, self.CIPHER_KEY)
        params_data = ct.hex()
        return {
            "User-Agent": "okhttp/3.12.1",
            "Content-Type": "application/x-protobuf",
            "publicParams": json.dumps({"paramsData": params_data})
        }

    def _device_payload(self):
        uid = uuid.uuid4().hex.upper()
        return {
            "country": "CN", "vName": self.VERSION, "cpuId": "MT6893Z%2FCZA", "young": 0,
            "facturer": "HUAWEI", "pkg": self.PKG, "uuid": uid, "resolution": "1080x2272",
            "mac": "02%3A00%3A00%3A00%3A00%3A00", "abid": self.ABID, "model": "LDPlayer",
            "plat": "android", "udid": uid, "dpi": "440", "net": "1", "lang": "zh",
            "brand": "HUAWEI", "density": "2.75", "appName": self.APPNAME, "cpu": "arm64-v8a",
            "chid": "10000", "carrier": "%E7%A7%BB%E5%8A%A8", "_vOsCode": "25", "vOs": "7.1.2",
            "v": 1, "tenantId": "", "vApp": self.V_APP, "device": 0, "androidID": "0123456789abcdef"
        }

    def _safe_post(self, endpoint, payload):
        url = self.HOST + endpoint
        headers = self._build_headers(payload)
        try:
            r = self.fetch(url, headers=headers, data=b"", timeout=8)
            if r and r.status_code == 200:
                ct = r.headers.get('Content-Type', '').lower()
                if 'json' in ct:
                    return r.json()
                return r.content
        except Exception as e:
            self._log(f"fetch failed: {e}")
        try:
            import requests
            r = requests.post(url, headers=headers, data=b"", timeout=(5, 10), verify=False)
            if r.status_code == 200:
                ct = r.headers.get('Content-Type', '').lower()
                if 'json' in ct:
                    return r.json()
                return r.content
        except Exception as e:
            self._log(f"requests failed: {e}")
        return {}

    def homeContent(self, filter):
        return {"class": [{"type_id": "20", "type_name": "电影"}, {"type_id": "30", "type_name": "电视剧"}], "filters": {}}

    def homeVideoContent(self):
        return {"list": []}

    def categoryContent(self, tid, pg, filter, extend):
        payload = self._device_payload()
        payload.update({
            "pagesize": "21", "typeId1": tid, "page": pg,
            "vodOrderBy": extend.get("extend_sort", "最新") if extend else "最新",
            "vodArea": extend.get("area", "") if extend else "",
            "vodLang": extend.get("lang", "") if extend else "",
            "vodClass": extend.get("class", "") if extend else "",
            "vodYear": extend.get("year", "") if extend else "",
        })
        self._safe_post("/api/proto/v5/drama/category", payload)
        return {"list": [], "page": int(pg), "pagecount": 1, "limit": 21, "total": 0}

    def detailContent(self, ids):
        payload = self._device_payload()
        payload["id"] = ids[0] if ids else ""
        self._safe_post("/api/proto/v5/drama/getDetail", payload)
        return {"list": []}

    def searchContent(self, key, quick, pg="1"):
        payload = self._device_payload()
        payload.update({"searchKeys": key, "page": pg, "pagesize": "21"})
        self._safe_post("/api/proto/v5/drama/search", payload)
        return {"list": [], "page": int(pg), "pagecount": 1, "limit": 21, "total": 0}

    def playerContent(self, flag, id, vipFlags):
        if any(id.lower().endswith(e) for e in (".mp4", ".m3u8", ".flv", ".mkv", ".avi", ".ts", ".mov", ".mpd", ".m4a", ".wmv")):
            return {"parse": 0, "url": id, "header": ""}
        try:
            info = json.loads(base64.b64decode(id).decode())
            payload = self._device_payload()
            if info.get("vodPlayFrom"): payload["vodPlayFrom"] = info["vodPlayFrom"]
            if info.get("playUrl"): payload["playUrl"] = info["playUrl"]
            self._safe_post("/api/proto/v5/videoUsableUrl", payload)
        except Exception:
            pass
        return {"parse": 0, "url": "", "header": ""}

    def isVideoFormat(self, url): return False
    def manualVideoCheck(self): return False
    def destroy(self): pass
    def close(self): self.destroy()
