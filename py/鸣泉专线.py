# -*- coding: utf-8 -*-
"""
鸣泉专线 - TVBox 原生 Spider (修复版：homeContent 无网络、请求带超时兜底)
api: "./lib/mtq.py"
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
        return "鸣泉专线"

    def init(self, extend=""):
        self._init_crypto()
        self._log("init done")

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
    _e = None

    def _log(self, msg):
        try:
            print(f"[鸣泉专线] {msg}")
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
