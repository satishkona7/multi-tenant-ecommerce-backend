import os
from dotenv import load_dotenv

load_dotenv("app/.env")

class Config:

    MONGO_URI = os.getenv("MONGO_URI")

    DATABASE_NAME = os.getenv("DATABASE_NAME")

    APP_PORT = int(os.getenv("APP_PORT", 5000))