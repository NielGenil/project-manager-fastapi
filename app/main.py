from fastapi import FastAPI
from .database import Base, engine
from .routers import auth, projects, taks

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Project Manager")

app.include_router(auth.router)
app.include_router(projects.router)
app.include_router(taks.router)