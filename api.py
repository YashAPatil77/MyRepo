
# api.py

def get_user(user_id):
    return {"id": user_id, "name": "Yash"}

def create_user(name):
    return {"id": 101, "name": name}

def delete_user(user_id):
    return f"User {user_id} deleted"

def update_user(user_id, name):
    return {"id": user_id, "name": name}
