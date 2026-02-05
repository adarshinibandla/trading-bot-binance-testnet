
import os, time, hmac, hashlib, requests, logging

BASE_URL = "https://testnet.binancefuture.com"

class BinanceClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY", "")
        self.secret_key = os.getenv("BINANCE_SECRET_KEY", "")
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})

    def _sign(self, params: dict):
        query = "&".join([f"{k}={v}" for k,v in params.items()])
        signature = hmac.new(self.secret_key.encode(), query.encode(), hashlib.sha256).hexdigest()
        params["signature"] = signature
        return params

    def place_order(self, payload: dict):
        payload["timestamp"] = int(time.time() * 1000)
        signed = self._sign(payload)
        resp = self.session.post(f"{BASE_URL}/fapi/v1/order", params=signed, timeout=10)
        resp.raise_for_status()
        return resp.json()
