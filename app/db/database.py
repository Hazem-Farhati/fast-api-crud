# app/db/database.py
from app.core.config import MONGO_URI, DB_NAME, COLLECTION_NAME
from pymongo import MongoClient

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]
