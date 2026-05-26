from pymongo import MongoClient
from setting1 import MONGO_CONFIG


class DBManager:
    def __init__(self):
        self.client = MongoClient(MONGO_CONFIG["URI"])
        self.db = self.client[MONGO_CONFIG["DB_NAME"]]
        self.collection = self.db['restaurants']

        self.collection.create_index([("search_city", 1)])
        self.collection.create_index([("name", 1), ("address", 1)])

    def find_by_city(self, city):
        return list(self.collection.find({"search_city": city}, {"_id": 0}))

    def save_restaurants(self, restaurants):
        if restaurants:
            for item in restaurants:
                self.collection.update_one(
                    {"name": item.get("name"), "address": item.get("address")},
                    {"$set": item},
                    upsert=True
                )

    def find_one_restaurant(self, name):
        return self.collection.find_one({"name": name}, {"_id": 0})


db_manager = DBManager()