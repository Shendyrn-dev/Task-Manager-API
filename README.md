# Task Manager API

A RESTful API for managing tasks, built with Python, FastAPI, PostgreSQL, and Docker.

## Features

- Create a new task
- Retrieve all tasks
- Retrieve a task by ID
- Update task information
- Delete a task
- Input validation using Pydantic
- Database migrations using Alembic
- Automated testing using Pytest
- Containerized application using Docker Compose

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend framework |
| PostgreSQL | Relational database |
| SQLAlchemy | ORM |
| Alembic | Database migrations |
| Pydantic | Data validation |
| Pytest | Automated testing |
| Docker | Containerization |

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
│   └── versions/
├── test/
│   └── test_main.py
├── .dockerignore
├── .gitignore
├── Dockerfile
├── compose.yaml
├── alembic.ini
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Docker Desktop
- Docker Compose
- Git

### Installation

1. Clone the repository:

```bash
git clone https://github.com/Shendyrn-dev/Task-Manager-API.git
cd Task-Manager-API
```

2. Create a `.env` file in the project root:

```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_secure_password
POSTGRES_DB=task_manager
DATABASE_URL=postgresql+psycopg://postgres:your_secure_password@localhost:5432/task_manager
```

Replace `your_secure_password` with your own password. Use the same password in both variables.

3. Start the application:

```bash
docker compose up -d --build
```

4. Apply database migrations:

```bash
docker compose exec api alembic upgrade head
```

## API Documentation

Once the application is running, access:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- Root endpoint: http://localhost:8000/

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/tasks/` | Create a task |
| GET | `/tasks/` | Retrieve all tasks |
| GET | `/tasks/{task_id}` | Retrieve a task |
| PATCH | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Running Tests

Run automated tests inside the API container:

```bash
docker compose exec api pytest -v
```

## Database Migrations

Apply migrations:

```bash
docker compose exec api alembic upgrade head
```

Check current migration:

```bash
docker compose exec api