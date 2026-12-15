from sqlalchemy import Column, Integer, String, Boolean, text
from .database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=False)
    title = Column(String(100), nullable=False)
    description = Column(String(500), nullable=True)
    completed = Column(
        Boolean, 
        default=False, 
        server_default=text("false"),
        nullable=False
    )