import os
from dotenv import load_dotenv

load_dotenv()

AMAP_CONFIG = {
    "CRAWLER_KEY": os.getenv("AMAP_CRAWLER_KEY", ""),
    "MAP_JS_KEY": os.getenv("AMAP_MAP_JS_KEY", ""),
    "MAP_SECURITY_CODE": os.getenv("AMAP_MAP_SECURITY_CODE", "")
}

MONGO_CONFIG = {
    "URI": os.getenv("MONGO_URI", "mongodb://localhost:27017/"),
    "DB_NAME": "zhice_db"
}

CRAWL_SETTINGS = {
    "MAX_PAGES": 2,
    "DEFAULT_KEYWORD": "美食"
}