from pymongo import MongoClient
from bson import ObjectId

class MongoDBManager:
    def __init__(self, uri="mongodb://localhost:27018", db_name="mcp_db"):
        # Gunakan port sesuai settingan Docker kamu (27018)
        self.client = MongoClient(uri)
        self.db = self.client[db_name]

    def insert_user(self, user_data):
        collection = self.db['users']
        result = collection.insert_one(user_data)
        return str(result.inserted_id)

    def get_user_by_name(self, name):
        """Pencarian fleksibel (tidak peka huruf besar/kecil)"""
        collection = self.db['users']
        # Menggunakan regex agar pencarian parsial dan case-insensitive berhasil
        query = {"nama": {"$regex": name, "$options": "i"}}
        user = collection.find_one(query)
        
        if user:
            # WAJIB: Ubah ObjectId menjadi string agar bisa dikirim ke AI
            user["_id"] = str(user["_id"])
            return user
        return None

    def close_connection(self):
        self.client.close()