#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
浮舟专线 - standalone spider
api: "./lib/浮舟专线.py"
Generated from bc.jar + 11.json reverse engineering
"""

import base64
import hashlib
import json
import random
import time
import uuid
import requests
from Crypto.Cipher import AES
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
from Crypto.Util.Padding import pad, unpad

class Spider:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "okhttp/3.12.1"})

    # ---- config for 浮舟专线 ----
    HOST = "http://198.16.60.3:6688/nfenzhu.php"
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
    MD5 = "34cda5cb69569bda704f669e756719f5"
    SHA1 = "9a14d31720573dd20a48cd21ef25b23a0ed5a0b1"
    PKG = "com.zitibaohe.jianzhuzigejianli.szxjb"
    VERSION = "1.0.6"
    ABID = "9a14d31720573dd20a48cd21ef25b23a0ed5a0b1d0a773c06e6ea52311eb9425f65df638a570f2b53814de894e4c026e2550b51b38acc5cecd70b17e6816436065b041051cf363ad5d147abdebf6266fb1395c7e8fbd1c80629cd27e6562f53aa4130e3df3cf35dee53dfd30e79ed2d9906f9bfd58cd78918510a2fb9207f1e21dba26b6c7352a8493da8a386716b70d7d79b6c0226d02f71cccebbfe5f53e17855e23ca4a520c254fc69cbcd595519acb85024e25614ffcb71174799dbe595f11cb830f5dc47a33663a0a91f279f41641f7345585f448fce602f1409f14e82819dae3c26e820db5ca4942087208580c33ac623669587481c23ca0d53b696bb80d24a6b5b5feb77debf0549fbef94ae5e04a7236484108bf4b07c901ac2377890e9b6ebb7157d4c6211ab3d118d414b4ff59c1553594487c32b7a4f66a19313aea19e106d9aad566e1ab44c590045af9736bfe0571c060e0dfb712843b2155ee786049c66efb304ea4150ac5ba1b21db83e5d731e35e272b2055ddd3de4c355e97a71fdd2d973b969db739f0ab14cbb0b9f14470dcc7b42514eaf53db10ebd445486229ac229957257a1dfefdae1cc79f07f12fb86517d4fac450fba61ae13b3df164bbb95f93713306cad81d0eb932c6b7bfc86068b8c9f8eaab5f81a78338b574d31aeb22885f876ec43b56eddc734fe7e59d6f3a5cf6f8c01f160ed950596adba6d7dcbe0f186249f8411a42292fc3fb9b8cdf6e43fe70a381f45d6e61df95e68a9dbd008564bf457f11511985e4772e151ba8673244a24c53c1f959db94795bda8ae52c7b9c145977269c20b82dcedfbd6164742b4389ce6823e12e3be36b79c05facabfeab2e58f53016e7240c0be1f18388c0345395e1bf2190be5ce43a431909c7e3ba39acb3baa0ffa58159529860b385b0b20b1b85ccc5dff40436f05738b1a1edea1a7e655404fdfaad05acdc598f28dcbbe39a3d8cbca9e2f1b1fb7c37e2eb6d4bfe7ae8cc260e22f052240f2c1aa507f5e536a2f29898f9fe93851f3529bd0b9008487932caf9c72ca00d3a413452f686c45d6bc6507e47f6da971b84a044481af0122bc3afc5390bbcc56198ab8026ed3452ffb4de92ca55d5d84d0249b2f8ba7caee58f6ea2a720e10a0ae7507a7b519a4739443d2e3a893ebbb7bb4dc347897ee4e6df5b2f8c6da99"
    APPNAME = "%E6%A9%98%E6%B1%81"
    V_APP = "106"
    CIPHER_KEY = "ed5fdsgucxumegqa"  # 16 bytes
    _e = None  # derived key for sig2/sig3

    def _init_crypto(self):
        if self._e is None:
            raw = self.MD5 + "######" + self.SHA1 + "~~~~~~" + self.PKG + ">>>+++" + self.V_APP
            # AES-ECB with KEYS[0], then base64, upper, take first16+last16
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

    def _build_params(self, payload_json):
        self._init_crypto()
        ts = int(time.time() * 1000)
        rnd = self._random_str(16)
        sig = self._rsa_sign(str(ts) + rnd + self.V_APP)
        # sig2/sig3 from AES-ECB of (ts+rnd) with KEYS[1]
        sig_raw = self._aes_ecb_enc(str(ts) + rnd, self.KEYS[1])
        sig2 = sig_raw[:8].hex()
        sig3 = sig_raw[8:].hex()
        payload_json.update({
            "sig": sig,
            "random_str": rnd,
            "timestamp": ts,
            "sig2": sig2,
            "sig3": sig3,
        })
        payload_str = json.dumps(payload_json, separators=(',', ':'))
        # AES-CBC with CIPHER_KEY as both key and iv
        ct = self._aes_cbc_enc(payload_str, self.CIPHER_KEY, self.CIPHER_KEY)
        params_data = ct.hex()
        return {
            "User-Agent": "okhttp/3.12.1",
            "Content-Type": "application/x-protobuf",
            "publicParams": json.dumps({"paramsData": params_data})
        }

    def _build_device_payload(self):
        uid = uuid.uuid4().hex.upper()
        return {
            "country": "CN",
            "vName": self.VERSION,
            "cpuId": "MT6893Z%2FCZA",
            "young": 0,
            "facturer": "HUAWEI",
            "pkg": self.PKG,
            "uuid": uid,
            "resolution": "1080x2272",
            "mac": "02%3A00%3A00%3A00%3A00%3A00",
            "abid": self.ABID,
            "model": "LDPlayer",
            "plat": "android",
            "udid": uid,
            "dpi": "440",
            "net": "1",
            "lang": "zh",
            "brand": "HUAWEI",
            "density": "2.75",
            "appName": self.APPNAME,
            "cpu": "arm64-v8a",
            "chid": "10000",
            "carrier": "%E7%A7%BB%E5%8A%A8",
            "_vOsCode": "25",
            "vOs": "7.1.2",
            "v": 1,
            "tenantId": "",
            "vApp": self.V_APP,
            "device": 0,
            "androidID": "0123456789abcdef"
        }

    def _req(self, endpoint, payload):
        url = self.HOST + endpoint
        headers = self._build_params(payload)
        try:
            r = self.session.post(url, data=b"", headers=headers, timeout=30)
            # Response is protobuf, but we can try to parse as JSON if it's not binary
            ct = r.headers.get("Content-Type", "")
            if "json" in ct.lower():
                return r.json()
            return r.content
        except Exception as e:
            return {"error": str(e)}

    def _parse_category_proto(self, data):
        # Simplified: just return raw for now
        return {"raw": data.hex() if isinstance(data, bytes) else data}

    def init(self, context=None, ext=None):
        pass

    def homeContent(self, filter):
        payload = self._build_device_payload()
        payload["orderBy"] = "type_id"
        data = self._req("/api/v3/drama/getCategory", payload)
        # Build minimal TVBox response
        return json.dumps({
            "class": [{"type_id": "20", "type_name": "电影"}, {"type_id": "30", "type_name": "电视剧"}],
            "filters": {}
        })

    def homeVideoContent(self):
        return json.dumps({"list": []})

    def categoryContent(self, tid, pg, filter, extend):
        payload = self._build_device_payload()
        payload.update({
            "pagesize": "21",
            "typeId1": tid,
            "page": pg,
            "vodOrderBy": extend.get("extend_sort", "最新") if extend else "最新",
            "vodArea": extend.get("area", "") if extend else "",
            "vodLang": extend.get("lang", "") if extend else "",
            "vodClass": extend.get("class", "") if extend else "",
            "vodYear": extend.get("year", "") if extend else "",
        })
        data = self._req("/api/proto/v5/drama/category", payload)
        return json.dumps({"list": [], "page": pg, "pagecount": 1, "limit": 21, "total": 0})

    def detailContent(self, ids):
        payload = self._build_device_payload()
        payload["id"] = ids[0] if ids else ""
        data = self._req("/api/proto/v5/drama/getDetail", payload)
        return json.dumps({"list": []})

    def searchContent(self, key, quick, pg="1"):
        payload = self._build_device_payload()
        payload.update({"searchKeys": key, "page": pg, "pagesize": "21"})
        data = self._req("/api/proto/v5/drama/search", payload)
        return json.dumps({"list": []})

    def playerContent(self, flag, id, vipFlags):
        # If direct playable URL
        if any(id.lower().endswith(ext) for ext in (".mp4", ".m3u8", ".flv", ".mkv", ".avi", ".ts", ".mov", ".mpd", ".m4a", ".wmv")):
            return json.dumps({"parse": 0, "playUrl": id, "header": ""})
        # Otherwise try to parse via API
        try:
            play_info = json.loads(base64.b64decode(id).decode())
            play_url = play_info.get("playUrl", "")
            play_from = play_info.get("vodPlayFrom", "")
        except Exception:
            play_url = id
            play_from = ""
        payload = self._build_device_payload()
        if play_from:
            payload["vodPlayFrom"] = play_from
        if play_url:
            payload["playUrl"] = play_url
        data = self._req("/api/proto/v5/videoUsableUrl", payload)
        return json.dumps({"parse": 0, "playUrl": "", "header": ""})

    def destroy(self):
        pass

if __name__ == "__main__":
    s = Spider()
    s.init(None, "AppV7Fz")
    print("home:", s.homeContent(True)[:200])
