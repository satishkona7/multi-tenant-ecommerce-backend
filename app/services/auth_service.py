from uuid import uuid4
from app.database import master_db

def signup_user(data):

    existing_user = master_db.users.find_one({
        "username": data.username
    })

    if existing_user:

        return {
            "message": "User already exists"
        }

    tenant_id = str(uuid4())

    user = {
        "username": data.username,
        "email": data.email,
        "password": data.password,
        "tenant_id": tenant_id
    }

    master_db.users.insert_one(user)

    return {
        "message": "Signup successful",
        "tenant_id": tenant_id
    }


def signin_user(data):

    user = master_db.users.find_one({
        "username": data.username,
        "password": data.password
    })

    if not user:

        return {
            "message": "Invalid credentials"
        }

    return {
        "message": "Signin successful",
        "tenant_id": user["tenant_id"]
    }


def get_user_tenant(username: str):

    user = master_db.users.find_one({
        "username": username
    })

    if not user:

        return None

    return user["tenant_id"]