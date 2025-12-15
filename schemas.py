from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class UserBase(BaseModel):
    email: str
    username: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool

    class Config:
        orm_mode = True

class MessageBase(BaseModel):
    content: str

class Message(MessageBase):
    id: int
    timestamp: datetime
    sender_id: int
    sender: User

    class Config:
        orm_mode = True