from fastapi import APIRouter
from utils.max_client import max_client

router = APIRouter(prefix="/balance")

@router.get("/")
async def check_balance():
    """查看餘額"""
    try:
        response = await max_client.make_request('GET', '/api/v2/members/me')
        
        if response.status_code == 200:
            data = response.json()
            balances = {}
            for account in data['accounts']:
                currency = account['currency']
                balance = float(account['balance'])
                if balance > 0:
                    balances[currency] = balance
            
            return {
                "success": True,
                "balances": balances,
                "max": balances.get('max', 0),
                "twd": balances.get('twd', 0)
            }
        else:
            return {
                "success": False,
                "error": f"API 回應錯誤 {response.status_code}",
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