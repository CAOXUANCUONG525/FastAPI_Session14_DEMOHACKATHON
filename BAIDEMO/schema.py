from pydantic import BaseModel, Field
from typing import Optional, Any

class CreateResponse(BaseModel):
    status_code : int
    message : str
    data : Optional[Any] = None 
    errors : Optional[Any] = None
    time_stamp: str
    path: str

class CreateTeam(BaseModel):
    country_name : str = Field(..., min_length= 1)
    coach_name : str 
    group_name : str
    point : int

class UpdateTeam(BaseModel):
    coach_name : str 
    group_name : str
    point : int

