from pymongo import MongoClient
from pymongo.errors import DuplicateKeyError

class MongoDBConnection:
    def __init__(self, uri, db_name, collection_name):
        self.client=MongoClient(uri)
        self.db=self.client[db_name]
        self.collection= self.db[collection_name]
    
    def insertOne(self,doc):
        try:
            self.collection.insert_one(doc)
            print(f"Inserted: {doc['title']}")
        except DuplicateKeyError:
            print(f"Duplicate skipped: {doc['title']}")
    def find(self,query={}):
        try:
            return self.collection.find(query)
        except Exception as e:
            return f"Error while finding doc, {e}"
        
    def update_one(self,search_query,update_query):
        try:
            return self.collection.update_one(search_query,update_query)
        except Exception as e:
            return f"Error while updating the doc,{e}"

