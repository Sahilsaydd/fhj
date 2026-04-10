from pydantic import BaseModel

class EmployeeCreate(BaseModel):
    name:str
    age:int
    department:str
    email: str

class EmployeeResponse(EmployeeCreate):
    id :int
    
    model_config ={"from_attributes": True}