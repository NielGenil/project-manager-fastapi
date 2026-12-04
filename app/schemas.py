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
    created_by: int | None
    created_at: datetime

class ProjectSimple(BaseModel):
    id: int
    name: str

class ProjectWithTaskOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    tasks: list[TaskOut] = []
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
    project: ProjectSimple | None
    created_by: int | None
    created_at: datetime
    status: str

class TaskUpdate(BaseModel):
    name: str | None = None
    status: str | None = None
    user: int | None = None
    project_id: int | None = None



