from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db
from ..security import get_current_user

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.get("", response_model=list[schemas.TaskOut], dependencies=[Depends(get_current_user)])
def list_task(search: str | None = None, skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    query = select(models.Task)
    if search:
        query = query.where(models.Task.name.ilike(f"%{search}%"))
    return db.scalars(query.offset(skip).limit(limit)).all()

@router.post("", response_model=schemas.TaskOut, dependencies=[Depends(get_current_user)])
def create_task(data: schemas.TaskCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    task = models.Task(**data.model_dump(), created_by=current_user.id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

@router.patch("/{task_id}", response_model=schemas.TaskOut, dependencies=[Depends(get_current_user)])
def update_task(task_id: int, data:schemas.TaskUpdate, db: Session = Depends(get_db)):
    task = db.get(models.Task, task_id)
    if not task:
        raise HTTPException(404, "Task not Found")
    for field, value in data.model_dump(exclude_unset=True, exclude_none=True).items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task
