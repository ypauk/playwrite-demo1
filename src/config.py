import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    base_url: str = os.getenv("BASE_URL")
    max_pages: int = int(os.getenv("MAX_PAGES", 3))
    headless: bool = os.getenv("HEADLESS", "True").lower() == "true"

settings = Settings()