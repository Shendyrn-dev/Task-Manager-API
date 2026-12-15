from pydantic import BaseModel, Field, ConfigDict, field_validator

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)

    @field_validator('title')
    @classmethod
    def validate_title(cls, value):
        value =value.strip()

        if not value:
            raise ValueError('Title must not be empty')
        
        return value


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    completed: bool | None = None

    @field_validator("title")
    @classmethod
    def validate_title(cls, value):
        if value is None:
            raise ValueError("Title must not be empty")
        
        value = value.strip()

        if not value:
            raise ValueError("Title must not be empty")

        return value

    @field_validator("completed")
    @classmethod
    def validate_completed(cls, value):
        if value is None:
            raise ValueError("Completed must not be empty")
        
        return value

class TaskResponse(BaseModel):             
    id: int
    title: str
    description: str | None = Field(default=None, max_length=500)
    completed: bool

    model_config = ConfigDict(
        from_attributes=True)
    

