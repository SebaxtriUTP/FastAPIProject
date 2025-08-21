from app.models import User
from app.config import db
from app.types import UserType, UserInput
from bson import ObjectId

async def get_users() -> list[UserType]:
    users = await db.client[db.database_name].users.find().to_list(100)
    return [UserType(
        id=str(user.get('_id', '')),
        name=user.get('name', ''),
        email=user.get('email', ''),
        age=user.get('age', 0)
    ) for user in users]

async def create_user(input: UserInput) -> UserType:
    new_user = {
        "name": input.name,
        "email": input.email,
        "age": input.age
    }
    result = await db.client[db.database_name].users.insert_one(new_user)
    new_user['id'] = str(result.inserted_id)
    return UserType(**new_user)