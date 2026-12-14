# Task Manager API

RESTful API untuk mengelola task (tugas) menggunakan Python dan FastAPI. Project ini dibuat sebagai latihan backend development dan portfolio.

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Docker
- Pytest

## Features

- Create task
- Get all tasks
- Get task by ID
- Update task
- Delete task
- Input validation
- Database migration
- Automated testing

## Project Structure

```text
task-manager-api/
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   └── schemas.py
├── migrations/
├── test/
│   └── test_main.py
├── .gitignore
├── alembic.ini
├── compose.yaml
├── requirements.txt
└── README.md
```

## Installation

Clone repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd task-manager-api
```

Create virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create `.env` based on your database configuration.

Start PostgreSQL:

```bash
docker compose up -d
```

Run database migrations:

```bash
alembic upgrade head
```

Run the application:

```bash
uvicorn app.main:app --reload
```

## API Documentation

After starting the application, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Running Tests

```bash
pytest -v
```

Current test result: **18 tests passed**.

## Author

Created as a backend development learning project.