from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# Base schema for common fields
class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None

# Schema for task creation
class TaskCreate(TaskBase):
    pass

# Schema for updating a task
class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

# Schema for task response
class TaskResponse(TaskBase):
    id: int
    completed: bool
    created_at: datetime
    updated_at: Optional[datetime] = None
    user_id: int

    class Config:
        from_attributes = True  # To work with ORM objects