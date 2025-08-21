from motor.motor_asyncio import AsyncIOMotorClient

class MongoDB:
    client: AsyncIOMotorClient = None
    database_name: str = "fastapi_project"

db = MongoDB()

async def connect_to_mongo(uri: str):
    db.client = AsyncIOMotorClient(uri)
    print(f"Connected to MongoDB: {uri}")
    print(f"Database: {db.database_name}")

async def close_mongo_connection():
    if db.client:
        db.client.close()
        print("Closed MongoDB connection")