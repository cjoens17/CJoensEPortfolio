# Cody Joens
# AnimalShelter.py
# Model / data access layer for full stack interactive dashboard

# Revised Jan, 2026 - enhancements for ePortfolio and CS Capstone
# MongoDB database moved to cloud // Additional functionality added to dashboard
# Cleaned up unused statements, added additional comments explaining
# functionality, removed hardcoded connection variables and added .env connection
# added retry logic, added timeouts, added sessions/transactions for database integrity and cloud pitfalls
# added compond indexes, added data type conversion to support new dashboard functionality
# added URL encoding to password to resolve issues with special characters

import os  # allow interaction with env file variables
from dotenv import load_dotenv  # allow interaction with env file variables
load_dotenv()  # Load in .env variables
import time  # add delays during retry logic
from pymongo import MongoClient  # connect to MongoDB
from pymongo.errors import AutoReconnect, ConnectionFailure  # error types for network issues
from bson.objectid import ObjectId  # MongoDB Unique ID
import urllib.parse


# retry on network failure decorator
def retry_on_network_fail(func):
    # (*args, **kwargs) for flexibility to support all CRUD methods via Programiz (https://www.programiz.com/python-programming/args-and-kwargs)
    def wrapper(*args, **kwargs):
        for i in range(3):  # attempt 3 times
            try:
                # try to execute CRUD method
                return func(*args, **kwargs)
            except (AutoReconnect, ConnectionFailure) as e:
                # If network error...
                print(f"Network Error: {e}. Retry attempt {i+1}/3...")  # ...print error message and retry attempt
                # Delay before retry
                time.sleep(3)  # 3 second delay
        return None  # if all 3 attempts fail
    return wrapper

class AnimalShelter(object):

    def __init__(self):
        # Use .env for security
        user = os.getenv("MONGO_USER")  # get user variable from .env
        password = os.getenv("MONGO_PASS")  # get password variable from .env
        host = os.getenv("MONGO_HOST")  # get password variable from .env

        # Use urllib.parse.quote to resolve special characters in pw via Medium, author A. Suresh (https://medium.com/@anshul.suresh99/how-to-handle-and-other-special-characters-in-database-passwords-with-sqlalchemy-ed25e90bd97a)
        encoded_password = urllib.parse.quote(password)

        # Build URI using encoded_password
        uri = f"mongodb+srv://{user}:{encoded_password}@{host}"

        # Get database and collection
        db_name = os.getenv("MONGO_DB")  # get db variable from .env
        col_name = os.getenv("MONGO_COL")  # get col variable from .env

        # Initialize connection
        self.client = MongoClient(
            uri,
            # timeout if server not found in 15sec
            serverSelectionTimeoutMS=15000,
            # timeout if connection takes longer than 30sec
            connectTimeoutMS=30000
        )
        # Define db and collection
        self.database = self.client[db_name]
        self.collection = self.database[col_name]

        # Implement compound index for drop-down menu queries, enhance performance of adjusting data view
        self.collection.create_index([
            ("sex_upon_outcome", 1),
            ("breed", 1),
            ("age_upon_outcome_in_weeks", 1)
        ])

    # Implement retry logic and sessions/transactions for database integrity and cloud pitfalls
    # Session/Transaction info via MongoDB (https://www.mongodb.com/docs/languages/python/pymongo-driver/v4.7/crud/transactions/#:~:text=the%20API%20documentation.-,Example,close()%20method.)
    @retry_on_network_fail  # add retry logic to method
    def create(self, data):  # method to insert document into MongoDB database and collection
        if data:
            # Start session for create
            with self.client.start_session() as session:
                # Start transaction to ensure all or nothing, true if successful, false and rollback if fail
                with session.start_transaction():
                    self.collection.insert_one(data, session=session)  # insert document from session
                return True
        return False

    # Implement retry logic for database integrity and cloud pitfalls
    @retry_on_network_fail  # add retry logic to method
    def read(self, query):  # method to query documents from MongoDB database and collection
        selection = self.collection.find(query)  # use read to find documents from database
        data = []  # initialize list for data
        # for loop to convert MongoDB _id to string data type; string conversion is necessary for selection logic in data table
        for doc in selection:
            doc['_id'] = str(doc['_id'])  # convert to string
            doc['id'] = doc['_id']  # map id to _id for dashboard
            data.append(doc)  # add doc to list for data
        return data  # return list of read data for data table

    # Implement retry logic and sessions/transactions for database integrity and cloud pitfalls
    # Session/Transaction info via MongoDB (https://www.mongodb.com/docs/languages/python/pymongo-driver/v4.7/crud/transactions/#:~:text=the%20API%20documentation.-,Example,close()%20method.)
    @retry_on_network_fail  # add retry logic to method
    def update(self, query, update_data, multiple=False):  # method to update documents in MongoDB database and collection
        if query and update_data:
            # update multiple records
            if multiple:
                result = self.collection.update_many(query, {'$set': update_data})
            # if single, update_one
            else:
                result = self.collection.update_one(query, {'$set': update_data})
                # return the number of objects modified in the collection
            return result.modified_count
        return 0

    # Implement retry logic and sessions/transactions for database integrity and cloud pitfalls
    # Session/Transaction info via MongoDB (https://www.mongodb.com/docs/languages/python/pymongo-driver/v4.7/crud/transactions/#:~:text=the%20API%20documentation.-,Example,close()%20method.)
    @retry_on_network_fail  # add retry logic to method
    def delete(self, query, multiple=False):  # method to delete documents in MongoDB database and collection
        if query:
                # if multiple, delete_many
                if multiple:
                    result = self.collection.delete_many(query)
                # if single, delete_one
                else:
                    result = self.collection.delete_one(query)
                # return the number of objects deleted from the collection
                return result.deleted_count
        return 0

