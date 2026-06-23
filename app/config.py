import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DATABASE_URL = os.getenv("DATABASE_URL")
    HF_MODEL_NAME = os.getenv("HF_MODEL_NAME", "Helsinki-NLP/opus-mt-en-ru")
    APP_HOST = os.getenv("APP_HOST", "0.0.0.0")
    APP_PORT = int(os.getenv("APP_PORT", 8000))
    MAX_TEXT_LENGTH = 1000

config = Config()