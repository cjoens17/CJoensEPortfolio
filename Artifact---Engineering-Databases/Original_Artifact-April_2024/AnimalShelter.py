# Cody Joens
# CS-340
# Project One
# April 5th, 2025

from pymongo import MongoClient
from bson.objectid import ObjectId


class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, username, password, host, port, db_name, col):
        # Initializing the MongoClient. This helps to
        # access the MongoDB databases and collections.
        #
        # Connection Variables
        #
        username = 'aacuser'
        password = 'SNHU1234'
        host = 'nv-desktop-services.apporto.com'
        port = 32006
        db_name = 'AAC'
        col = 'animals'
        #
        # Initialize Connection
        #
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (username,password,host,port))
        self.database = self.client['%s' % (db_name)]
        self.collection = self.database['%s' % (col)]

# A method that inserts a document into a specified MongoDB database and collection
    def create(self, data):
        if data is not None:
            try:
                self.database.animals.insert_one(data)  # data should be dictionary
                return True
            except Exception as e:
                print(f"An error occurred: {e}")
                return False
        else:
            raise Exception("Nothing to save, because data parameter is empty")

# A method that queries for documents from a specified MongoDB database and collection
    def read(self, query):
        if query is not None:
            try:
                documents = list(self.collection.find(query))
                return documents
            except Exception as e:
                print(f"An error has occurred: {e}")
                return[]

# A method that updates documents in a specified MongoDB database and collection
    def update(self, query, update_data, multiple=False):
        if query is not None and update_data is not None:
            try:
                # if multiple, update_many
                if multiple:
                    result = self.collection.update_many(query, {'$set': update_data})
                # if single, update_one
                else:
                    result = self.collection.update_one(query, {'$set': update_data})
                # return the number of objects modified in the collection
                return result.modified_count
            except Exception as e:
                print(f"An error occurred: {e}")
                return 0
        else:
            raise Exception("Query must not be empty")

# A method that deletes documents from a specified MongoDB database and collection
    def delete(self, query, multiple=False):
        if query is not None:
            try:
                # if multiple, delete_many
                if multiple:
                    result = self.collection.delete_many(query)
                # if single, delete_one
                else:
                    result = self.collection.delete_one(query)
                # return the number of objects deleted from the collection
                return result.deleted_count
            except Exception as e:
                print(f"An error occurred: {e}")
                return 0
        else:
            raise Exception("Query must not be empty")
