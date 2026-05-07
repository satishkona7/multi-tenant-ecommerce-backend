from pymongo import MongoClient
from app.config import Config

client = MongoClient(Config.MONGO_URI)

master_db = client["master_db"]

def get_tenant_database(tenant_id: str):

    database_name = f"tenant_{tenant_id}"

    return client[database_name]