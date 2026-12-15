from pydantic import BaseModel, EmailStr


class Message(BaseModel):
    message: str


class UserIn(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr
