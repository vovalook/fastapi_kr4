from pydantic import BaseModel, EmailStr, conint, constr
from typing import Optional


class ProductCreate(BaseModel):
    title: str
    price: float
    count: int
    description: str


class ProductResponse(ProductCreate):
    id: int

    class Config:
        from_attributes = True


class User(BaseModel):
    username: str
    age: conint(gt=18)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = "Unknown"
