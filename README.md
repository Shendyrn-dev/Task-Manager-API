# Task Manager API

A RESTful API for managing tasks, built with Python, FastAPI, PostgreSQL, and Docker.

## Live Demo

- **API Base URL:** https://task-manager-api.ethiodeploy.app/
- **Swagger UI:** https://task-manager-api.ethiodeploy.app/docs
- **ReDoc:** https://task-manager-api.ethiodeploy.app/redoc

The application is deployed on EthioDeploy and uses Neon PostgreSQL as its production database.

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
- Cloud deployment with PostgreSQL database

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend framework |
| PostgreSQL | Relational database |
| Neon | Managed cloud PostgreSQL |
| SQLAlchemy | ORM |
| Alembic | Database migrations |
| Pydantic | Data validation |
| Pytest | Automated testing |
| Docker | Containerization |
| EthioDeploy | Application hosting |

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

Once the application is running locally, access:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- Root endpoint: http://localhost:8000/

For the deployed application:

- Swagger UI: https://task-manager-api.ethiodeploy.app/docs
- ReDoc: https://task-manager-api.ethiodeploy.app/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/tasks/` | Create a task |
| GET | `/tasks/` | Retrieve all tasks |
| GET | `/tasks/{task_id}` | Retrieve a task by ID |
| PATCH | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Example Request

Create a task using `POST /tasks/`:

```json
{
  "title": "Learn FastAPI",
  "description": "Build a REST API",
  "completed": false
}
```

Example response:

```json
{
  "id": 1,
  "title": "Learn FastAPI",
  "description": "Build a REST API",
  "completed": false
}
```

## Running Tests

Run automated tests inside the API container:

```bash
docker compose exec api pytest -v
```

**Test results:** 21 tests passed.

## Database Migrations

Apply migrations:

```bash
docker compose exec api alembic upgrade head
```

Check current migration:

```bash
docker compose exec api alembic current
```

View available migration revisions:

```bash
docker compose exec api alembic history
```

## Deployment

The application is deployed using:

- **Hosting:** EthioDeploy
- **Database:** Neon PostgreSQL
- **Containerization:** Docker

The production `DATABASE_URL` is configured through the EthioDeploy environment variables. Database credentials are not stored in the GitHub repository.

## License

This project is developed for learning purposes and as a backend development portfolio project.
