from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class User(BaseModel):
    id: str
    email: str
    age: int
    is_admin: bool

@router.get("/users/{cat}")
async def get_users(id: int, cat):
    return {"id": id, "cat": cat}

@router.post("/users")
async def save_users(user: User):
    return user