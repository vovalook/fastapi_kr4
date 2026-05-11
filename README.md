# FastAPI KR4

Простое приложение на FastAPI.

## Установка

```bash
pip install -r requirements.txt
```

## Запуск

```bash
uvicorn app.main:app --reload
```

## Swagger

http://127.0.0.1:8000/docs

## Миграции

Создать миграцию:

```bash
alembic revision --autogenerate -m "migration"
```

Применить миграции:

```bash
alembic upgrade head
```

## Тесты

```bash
pytest
```
