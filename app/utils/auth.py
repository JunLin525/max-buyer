import hmac
import hashlib
import json
import time
import base64
from config.settings import settings

def sign_request(method: str, path: str, params: dict = None):
    if params is None:
        params = {}
    
    nonce = int(time.time() * 1000)
    
    # 所有請求的 payload 都包含 path, nonce 和參數
    payload_dict = {
        'path': path,
        'nonce': nonce,
        **params
    }
    
    payload = base64.b64encode(json.dumps(payload_dict, separators=(',', ':')).encode()).decode()
    signature = hmac.new(settings.MAX_SECRET_KEY.encode(), payload.encode(), hashlib.sha256).hexdigest()
    
    return {
        'X-MAX-ACCESSKEY': settings.MAX_ACCESS_KEY,
        'X-MAX-PAYLOAD': payload,
        'X-MAX-SIGNATURE': signature,
        'Content-Type': 'application/json'
    }, nonce