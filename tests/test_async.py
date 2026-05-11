import pytest
from httpx import AsyncClient, ASGITransport
from faker import Faker

from app.main import app

faker = Faker()


@pytest.mark.asyncio
async def test_create_user():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:

        response = await ac.post(
            "/users",
            json={
                "username": faker.user_name(),
                "age": 25,
                "email": faker.email(),
                "password": "password12"
            }
        )

    assert response.status_code == 200


@pytest.mark.asyncio
async def test_validation_error_async():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:

        response = await ac.post(
            "/users",
            json={
                "username": "abc",
                "age": 10,
                "email": "bademail",
                "password": "123"
            }
        )

    assert response.status_code == 422
