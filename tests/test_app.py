from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "FastAPI KR4"


def test_custom_exception_a():
    response = client.get("/error-a")

    assert response.status_code == 400


def test_custom_exception_b():
    response = client.get("/error-b")

    assert response.status_code == 404


def test_validation_error():
    response = client.post(
        "/users",
        json={
            "username": "test",
            "age": 10,
            "email": "wrong",
            "password": "123"
        }
    )

    assert response.status_code == 422
