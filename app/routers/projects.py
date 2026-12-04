from fastapi import HTTPException, Depends, APIRouter
from sqlalchemy import select
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db
from ..security import get_current_user, required_role

router = APIRouter(prefix="/projects", tags=["projects"])

@router.get("", response_model=list[schemas.ProjectOut], dependencies=[Depends(get_current_user)])
def list_projets(search: str | None = None, skip: int = 0, limit: int = 20, db:Session = Depends(get_db)):
    query = select(models.Project)
    if search:
        query = query.where(models.Project.name.ilike(f"%{search}%"))
    return db.scalars(query.offset(skip).limit(limit)).all()

@router.get("/{project_id}", response_model=schemas.ProjectWithTaskOut, dependencies=[Depends(get_current_user)])
def get_project(project_id: int, db: Session = Depends(get_db)):
    project = db.get(models.Project, project_id)
    if not project:
        raise HTTPException(404, "Project not found")
    return project

@router.post("", response_model=schemas.ProjectOut, status_code=201, dependencies=[Depends(required_role("staff", "manager"))])
def create_project(data: schemas.ProjectCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    project = models.Project(**data.model_dump(), created_by=current_user.id)
    db.add(project)
    db.commit()
    db.refresh(project)
    return project

@router.put("/{project_id}", response_model=schemas.ProjectOut, dependencies=[Depends(get_current_user)])
def update_project(project_id: int, data: schemas.ProjectCreate, db: Session = Depends(get_db)):
    project = db.get(models.Project, project_id)
    if not project:
        raise HTTPException(404, "Project not found")
    for field, value in data.model_dump().items():
        setattr(project, field, value)
    db.commit()
    db.refresh(project)
    return project