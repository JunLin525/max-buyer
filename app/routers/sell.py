from fastapi import APIRouter
from utils.max_client import max_client
import httpx
from config.settings import settings

router = APIRouter(prefix="/sell")

@router.post("/")
async def sell_max():
    """賣出350元台幣等值的MAX"""
    try:
        # 1. 獲取當前價格
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{settings.BASE_URL}/api/v2/tickers/maxtwd")
            ticker = response.json()
            price = float(ticker['last'])
        
        # 2. 計算要賣多少MAX
        amount = 350
        volume = amount / price
        
        # 3. 準備賣出訂單參數
        order_params = {
            'market': 'maxtwd',
            'side': 'sell',
            'volume': str(round(volume, 6)),
            'ord_type': 'market'
        }
        
        # 4. 發送賣出訂單
        response = await max_client.make_request('POST', '/api/v2/orders', order_params)
        
        if response.status_code == 200:
            result = response.json()
            return {
                "success": True,
                "message": f"成功賣出 {volume:.6f} MAX，價值約 {amount} TWD",
                "price": price,
                "volume": volume,
                "order": result
            }
        else:
            return {
                "success": False,
                "error": f"賣出失敗 {response.status_code}",
                "details": response.text
            }
            
    except ValueError as e:
        # 捕捉環境變數缺失錯誤
        return {
            "success": False,
            "error": str(e),
            "error_type": "ConfigurationError"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "error_type": type(e).__name__
        }