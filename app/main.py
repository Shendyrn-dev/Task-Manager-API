from fastapi import FastAPI
from .database import engine, Base
from . import models
from .routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Manager API",
    description="REST API for managing tasks",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def home():
    return {"message": "Task Manager API is running!"}