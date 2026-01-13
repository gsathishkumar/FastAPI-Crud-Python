from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    name: str
    email: str

class UserUpdate(BaseModel):
    user_id: int
    name: Optional[str] = None
    email: Optional[str] = None