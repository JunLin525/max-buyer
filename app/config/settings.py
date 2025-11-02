import os
from dotenv import load_dotenv

# 載入環境變數
load_dotenv()

class Settings:
    # MAX API 配置
    MAX_ACCESS_KEY: str = os.getenv("MAX_ACCESS_KEY")
    MAX_SECRET_KEY: str = os.getenv("MAX_SECRET_KEY")
    BASE_URL: str = os.getenv("BASE_URL")
    
    def __init__(self):
        # 驗證必要的環境變數
        if not all([self.MAX_ACCESS_KEY, self.MAX_SECRET_KEY, self.BASE_URL]):
            missing = []
            if not self.MAX_ACCESS_KEY: missing.append("MAX_ACCESS_KEY")
            if not self.MAX_SECRET_KEY: missing.append("MAX_SECRET_KEY")
            if not self.BASE_URL: missing.append("BASE_URL")
            raise ValueError(f"缺少必要的環境變數: {', '.join(missing)}")

# 全域設定實例
settings = Settings()