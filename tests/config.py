import os
from dotenv import load_dotenv

load_dotenv()

ENV = os.getenv("ENV", "DEV")  # default DEV

URLS = {
    "DEV": os.getenv("BASE_URL_DEV"),
    "STAGING": os.getenv("BASE_URL_STAGING"),
    "PROD": os.getenv("BASE_URL_PROD")
}

BASE_URL = URLS[ENV]