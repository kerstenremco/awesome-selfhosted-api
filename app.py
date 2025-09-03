from typing import List


from fastapi import FastAPI, Depends, HTTPException
from database import Tag, get_db, Project
from build import build_datastore
from pydantic import BaseModel

app = FastAPI()


class TagModel(BaseModel):
    id: int
    name: str
    description: str = None

    class Config:
        orm_mode = True


class PlatformModel(BaseModel):
    id: int
    name: str
    description: str = None

    class Config:
        orm_mode = True


class ProjectModel(BaseModel):
    id: int
    name: str
    website_url: str = None
    source_code_url: str = None
    description: str = None
    licenses: str = None
    platforms: List[PlatformModel] = []
    tags: List[TagModel] = []

    class Config:
        orm_mode = True


@app.get("/")
def read_root():
    return {"Awesome": "Self Hosted"}


@app.get("/projects/", response_model=List[ProjectModel])
def read_projects(db=Depends(get_db)):
    projects = db.query(Project).all()
    return projects


@app.get("/projects/{project_id}", response_model=ProjectModel)
def read_project(project_id: int, db=Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@app.get("/tags/", response_model=List[TagModel])
def read_tags(db=Depends(get_db)):
    tags = db.query(Tag).all()
    return tags


@app.get("/tags/{tag_name}/projects", response_model=List[ProjectModel])
def read_projects_by_tag(tag_name: str, db=Depends(get_db)):
    tag = db.query(Tag).filter(Tag.name == tag_name).first()
    if tag is None:
        raise HTTPException(status_code=404, detail="Tag not found")
    return tag.projects


@app.get("/build")
def build():
    build_datastore()
    return {"message": "Database built successfully."}
