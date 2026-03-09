from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["fraud_detection"]

collection = db["transactions"]

def save_transaction(data):

    collection.insert_one(data)