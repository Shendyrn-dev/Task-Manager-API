
import sys
from pathlib import Path
from urllib import response

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base
from app.database import get_db
from app import models


# TEST DATABASE
SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# DATABASE OVERRIDE
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


# TEST CLIENT FIXTURE
@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)
    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)


# 1. HOME
def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Task Manager API is running!"
    }


# 2. CREATE TASK
def test_create_task(client):
    response = client.post(
        "/tasks",
        json={
            "title": "Test Task",
            "description": "This is a test task"
        }
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Test Task"
    assert response.json()["description"] == "This is a test task"


# 3. READ ALL TASKS
def test_get_all_tasks(client):
    client.post(
        "/tasks",
        json={"title": "Task 1", "description": "First task"}
    )

    client.post(
        "/tasks",
        json={"title": "Task 2", "description": "Second task"}
    )

    response = client.get("/tasks")

    assert response.status_code == 200
    assert len(response.json()) == 2


# 4. READ TASK DETAIL
def test_get_task_detail(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Test Task", "description": "Detail test"}
    )

    task_id = create_response.json()["id"]

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["id"] == task_id
    assert response.json()["title"] == "Test Task"


# 5. UPDATE TASK
def test_update_task(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Old Task", "description": "Old description"}
    )

    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={
            "title": "Updated Task",
            "description": "Updated description",
            "completed": True
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated Task"
    assert response.json()["description"] == "Updated description"
    assert response.json()["completed"] is True


# 6. DELETE TASK
def test_delete_task(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Delete Task", "description": "Will be deleted"}
    )

    task_id = create_response.json()["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 204
    assert response.content == b""


# 7. VERIFY DELETION
def test_verify_task_deleted(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Delete Task", "description": "Deletion test"}
    )

    task_id = create_response.json()["id"]

    client.delete(f"/tasks/{task_id}")

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 404


# 8. TASK NOT FOUND
def test_create_task_not_found(client):
    response = client.get("/tasks/99999")

    assert response.status_code == 404


# 9. INVALID TASK
def test_invalid_task(client):
    response = client.post(
        "/tasks",
        json={"title": "", "description": "Invalid task"}
    )

    assert response.status_code == 422


# 10. EMPTY UPDATE PAYLOAD
def test_update_task_empty_payload(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Test Task", "description": "Testing empty update"}
    )

    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={}
    )

    assert response.status_code == 422


# 11. WHITESPACE TITLE
def test_create_task_with_whitespace_title(client):
    response = client.post(
        "/tasks",
        json={"title": "   ", "description": "Whitespace test"}
    )

    assert response.status_code == 422


# 12. TITLE TOO LONG
def test_create_task_title_too_long(client):
    response = client.post(
        "/tasks",
        json={"title": "a" * 101, "description": "Long title test"}
    )

    assert response.status_code == 422

# 13. UPDATE TOO LONG
def test_update_task_title_too_long(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Original task"}
    )

    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"title": "a" * 101}
    )

    assert response.status_code == 422

# 14. UPDATE DESCRIPTION TOO LONG
def test_update_task_description_too_long(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Original task"}
    )

    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"description": "a" * 501}
    )

    assert response.status_code == 422

# 15. CREATE DESCRIPTION TOO LONG
def test_create_task_description_too_long(client):
    response = client.post(
        "/tasks",
        json={"title": "Test task", "description": "a" * 501}
    )

    assert response.status_code == 422

# 16. UPDATE TASK WHITESPACE TITLE
def test_update_task_with_whitespace_title(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Original task"}
    )

    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"title": "   "}
    )

    assert response.status_code == 422

def test_update_task_title_null(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Original task"}
    )

    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"title": None}
    )

    assert response.status_code == 422

def test_delete_task_not_found(client):
    response = client.delete("/tasks/99999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"

# 17. UPDATE COMPLETED NULL
def test_update_task_completed_null(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Original task"}
    )

    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"completed": None}
    )

    assert response.status_code == 422

# 18. UPDATE TASK COMPLETED FALSE
def test_update_task_completed_false(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Original task"}
    )

    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"completed": False}
    )

    assert response.status_code == 200
    assert response.json()["completed"] is False

# 19. PARTIAL UPDATE PRESERVES OTHER FIELDS
def test_partial_update_preserves_other_fields(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Original task", "description": "Original description"}
    )

    task_id = create_response.json()["id"]

    client.patch(
        f"/tasks/{task_id}",
        json={"completed": True}
    )

    response = client.patch(
        f"/tasks/{task_id}",
        json={"title": "Updated task"}
    )

    assert response.status_code == 200
    assert response.json()["completed"] is True
    assert response.json()["title"] == "Updated task"
    assert response.json()["description"] == "Original description"