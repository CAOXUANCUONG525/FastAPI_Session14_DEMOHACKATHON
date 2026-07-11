from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, get_db
from sqlalchemy import text
from moduls import Base
from services import create_group_services,get_team_services, update_team_service, get_team_id_services, delete_team_id_services, search_team_services,sort_team_services_lower
from schema import CreateTeam, UpdateTeam
from fastapi import Request
from typing import Optional, Literal

Base.metadata.create_all(bind = engine)
app = FastAPI()

@app.get("/test")
def get_connect_db(db: Session = Depends(get_db)):
    db.execute(text('SELECT 1'))
    return {
        "message": "Thành công"
    }

@app.get("/teams/search")
def search_team(group_name : str, request: Request, db: Session = Depends(get_db)):
    item = search_team_services(group_name, request, db)
    return item

@app.get("/teams/sort")
def sort_group_point(request: Request, require: Optional[Literal["asc","desc"]] = "desc", db: Session = Depends(get_db)):
    item = sort_team_services_lower(require, request, db)
    return item

@app.get("/teams")
def get_team(request: Request, db: Session = Depends(get_db)):
    item = get_team_services(request, db)
    return item

@app.get("/teams/{team_id}")
def get_team_id(team_id: int , request: Request, db: Session = Depends(get_db)):
    item = get_team_id_services(team_id, request, db)
    return item

@app.post("/teams")
def create_team(data: CreateTeam, request: Request, db: Session = Depends(get_db)):
    item = create_group_services(request, db, data )
    return item

@app.put("/teams/{team_id}")
def update_data(data: UpdateTeam, team_id: int , request: Request, db: Session = Depends(get_db)):
    item = update_team_service(data, team_id, request, db)
    return item

@app.delete("/teams/{team_id}")
def delete_team_id(team_id: int , request: Request, db: Session = Depends(get_db)):
    item = delete_team_id_services(team_id, request, db)
    return item
