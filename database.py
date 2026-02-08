import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

# Connect to the cluster
client = AsyncIOMotorClient(os.getenv("MONGO_URL"))

# Select your database (FastAPI will create this if it doesn't exist)
db = client.waiting_list_app

# Select your collection (where the names go)
collection = db.users