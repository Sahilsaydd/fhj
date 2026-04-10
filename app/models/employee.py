from sqlalchemy import Column , Integer ,String
from app.db.database import Base

class Employee(Base):
    __tablename__  ="employees"
    
    id = Column(Integer , primary_key=True , index=True)
    name = Column(String , nullable=False)
    age = Column(Integer , nullable=False)
    department = Column(String , nullable=False)
     # ✅ NEW COLUMN
    email = Column(String, unique=True, index=True)