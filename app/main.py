from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from fastapi.exceptions import RequestValidationError

from .database import Base, engine, SessionLocal
from .models import Product
from .schemas import ProductCreate, ProductResponse, User
from .exceptions import CustomExceptionA, CustomExceptionB
from .handlers import (
    custom_exception_a_handler,
    custom_exception_b_handler,
    validation_exception_handler
)

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_exception_handler(CustomExceptionA, custom_exception_a_handler)
app.add_exception_handler(CustomExceptionB, custom_exception_b_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "FastAPI KR4"}


@app.post("/products", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    new_product = Product(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product


@app.get("/error-a")
def error_a():
    raise CustomExceptionA("Custom exception A")


@app.get("/error-b")
def error_b():
    raise CustomExceptionB("Resource not found")


@app.post("/users")
def create_user(user: User):
    return {
        "message": "User created",
        "user": user
    }
