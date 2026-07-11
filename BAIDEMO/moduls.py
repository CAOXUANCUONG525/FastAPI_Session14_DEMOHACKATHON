from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class GroupModel(Base):
    __tablename__ = "Worl_Cup"
    id = Column(Integer, autoincrement= True, primary_key= True)
    country_name = Column(String(50), nullable= False, unique= True)
    coach_name = Column(String(50), nullable= False)
    group_name = Column(String(50), nullable= False)
    point = Column(Integer, nullable= False)