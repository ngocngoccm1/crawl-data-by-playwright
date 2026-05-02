import os
from datetime import datetime

class Settings:
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    PROFILE_PATH = os.path.join(BASE_DIR, "profiles", "shopee")

    # 📌 tạo tên file theo thời gian
    def get_output_path(self):
        now = datetime.now().strftime("%Y%m%d_%H%M%S")
        return os.path.join(self.BASE_DIR, "data", f"output_{now}.csv")

    HEADLESS = False

    TIMEOUT = 30000
    RETRY_COUNT = 3

    MIN_DELAY = 2
    MAX_DELAY = 5


settings = Settings()