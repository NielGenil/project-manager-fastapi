from datetime import datetime
from pydantic import BaseModel, EmailStr, Field, ConfigDict

class UserCreate(BaseModel):
    email: EmailStr
    name: str
    role: str
    password: str = Field(min_length=6)

class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email: EmailStr
    name: str
    role: str

class Token(BaseModel):
    access_token: str
    token_type: str = "Bearer"

class ProjectCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str

class ProjectOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    task: list[TaskCreate] = []
    created_by: int | None
    created_at: datetime

class TaskCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str
    user: int | None = None
    project_id: int

class TaskOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    user: int
    project_id: int
    created_by: int
    created_at: datetime