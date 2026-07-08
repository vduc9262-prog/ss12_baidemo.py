
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column,Integer,String,DateTime

Base = declarative_base()

class ClassroomModel(Base):
    __tablename__ = "classes"
    id =Column(Integer,autoincrement=True,primary_key=True)
    class_code = Column(String(50), nullable= False)
    Name = Column(String(150), nullable= False)
    decription =Column(String(250), nullable= False)
    created_code = Column(DateTime, nullable= False)

