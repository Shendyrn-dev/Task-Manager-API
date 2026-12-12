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
from app.routes import get_db
from app import models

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

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)
    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)

def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Task Manager API is running!"}

def test_create_task(client):
    response = client.post(
        '/tasks',
        json={"title": "Test Task", "description": "This is a test task"}
    )

    assert response.status_code == 201
    task_id = response.json()["id"]
    assert response.json()["title"] == "Test Task"

    #READ ALL
    response = client.get("/tasks")
    assert response.status_code == 200
    assert len(response.json()) == 1

    #READ DETAIL
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Test Task"

    #UPDATE
    response = client.put(
        f"/tasks/{task_id}",
        json={"title": "Updated Task", "description": "This task has been updated", "completed": True}
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated Task"

    #DELETE
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204
    assert response.content == b''

    #VERTIFY DELETION
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 404

def test_create_task_not_found(client):
    response = client.get("/tasks/99999")
    assert response.status_code == 404

def  test_invalid_task(client):
    response = client.post(
        '/tasks',
        json={"title": "", "description": "This is a test task"}
    )
    assert response.status_code == 422

def test_update_task_empty_payload(client):
    #CREATE TASK
    response = client.post(
        "/tasks",
        json={
            "title": "Test Task",
            "description": "testing empty update"
        }
    )

    task_id = response.json()["id"]

    #UPDATE WITH EMPTY DATA
    response = client.put(
        f"/tasks/{task_id}",
        json={}
    )
    assert response.status_code == 422

def test_create_task_with_whitespace_title(client):
    response = client.post(
        '/tasks',
        json={"title": "   ", 
              "description": "This is a test task"
        }
    )

    assert response.status_code == 422

def test_create_task_title_too_long(client):
    response = client.post(
        '/tasks',
        json={"title": "a" * 101,
                "description": "Testing long title"
            }
    )

    assert response.status_code == 422


def test_invalid_task(client):
    response = client.post(
        '/tasks',
        json={"title": "", 
              "description": "This is a test task"}
    )
    assert response.status_code == 422
