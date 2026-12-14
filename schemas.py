from datetime import date
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field, model_validator


class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class TaskStatus(str, Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"


class TaskCreateRequest(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    estimated_hours: float = Field(ge=0, le=100)
    task_code: str = Field(pattern=r"^TSK-\d{3}$", examples=["TSK-101"])
    priority: Priority
    status: TaskStatus
    start_date: date
    due_date: date

    @model_validator(mode="after")
    def validate_dates(self):
        if self.due_date < self.start_date:
            raise ValueError("due_date cannot be earlier than start_date")
        return self