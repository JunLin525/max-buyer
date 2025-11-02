from fastapi import FastAPI, HTTPException
import httpx
import hmac
import hashlib
import json
import time
import base64
import os
from dotenv import load_dotenv
from routers import sell, buy, balance

load_dotenv()

app = FastAPI()

app.include_router(sell.router)
app.include_router(buy.router)  
app.include_router(balance.router)

# 從 .env 讀取設定
ACCESS_KEY = os.getenv("MAX_ACCESS_KEY")
SECRET_KEY = os.getenv("MAX_SECRET_KEY")
BASE_URL = os.getenv("BASE_URL")







@app.get("/")
def root():
    return {"message": "MAX 交易 API", "endpoints": ["/sell", "/buy", "/balance"]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)