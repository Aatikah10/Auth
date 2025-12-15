from pydantic import BaseModel, EmailStr
from typing import Optional

class Signup(BaseModel):
    email: EmailStr
    password: str
    fullName: Optional[str] = None

class Login(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    fullName: Optional[str] = None

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class PostCreate(BaseModel):
    title: str
    content: str


class PostOut(BaseModel):
    id: int
    title: str
    content: str
    userId: int

    class Config:
        orm_mode = True
