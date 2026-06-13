from datetime import datetime
from typing import Literal

from pydantic import ConfigDict
from sqlmodel import Field, SQLModel

TaskStatus = Literal["todo", "in_progress", "done"]


class ProjectCreate(SQLModel):
    name: str = Field(min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=500)


class ProjectUpdate(SQLModel):
    name: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=500)


class ProjectRead(ProjectCreate):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TaskCreate(SQLModel):
    title: str = Field(min_length=1, max_length=160)
    description: str | None = Field(default=None, max_length=500)
    status: TaskStatus = "todo"


class TaskUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=160)
    description: str | None = Field(default=None, max_length=500)
    status: TaskStatus | None = None


class TaskRead(TaskCreate):
    id: int
    project_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
