import httpx
from utils.auth import sign_request
from config.settings import settings

class MaxAPIClient:
    def __init__(self):
        self.BASE_URL = settings.BASE_URL
    
    async def make_request(self, method: str, path: str, params: dict = None):
        """通用 API 請求方法"""
        headers, nonce = sign_request(method, path, params)
        
        async with httpx.AsyncClient() as client:
            if method.upper() == 'GET':
                # GET 請求需要把 nonce 放在 query string
                query_params = {'nonce': nonce}
                if params:
                    query_params.update(params)
                response = await client.get(f"{self.BASE_URL}{path}", headers=headers, params=query_params)
            elif method.upper() == 'POST':
                # POST 請求的 body 必須包含 nonce 和所有參數
                body = {'nonce': nonce}  # 這行很重要！
                if params:
                    body.update(params)
                response = await client.post(f"{self.BASE_URL}{path}", headers=headers, json=body)
            elif method.upper() == 'DELETE':
                response = await client.delete(f"{self.BASE_URL}{path}", headers=headers)
            else:
                raise ValueError(f"不支援的 HTTP 方法: {method}")
            
            return response

# 全域客戶端實例
max_client = MaxAPIClient()