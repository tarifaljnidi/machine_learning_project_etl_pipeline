
from pymongo.mongo_client import MongoClient

uri = "mongodb+srv://tarifaljnidi2021_db_user:UR8GokORpCB1UiId@cluster0.blvmgsl.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

# Create a new client and connect to the server
client = MongoClient(uri)

# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)