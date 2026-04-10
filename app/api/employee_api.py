from fastapi import APIRouter ,Depends ,HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import get_db
from app.schemas.employee import EmployeeCreate , EmployeeResponse
from app.crud import employee_Crud as crud
from app.core.deps import get_current_user
router = APIRouter()

@router.post("/employees",response_model=EmployeeResponse)
async def create_employee(data:EmployeeCreate ,db: AsyncSession = Depends(get_db)):
    return await crud.create_employee(db,data)


@router.get("/employees", response_model=list[EmployeeResponse])
async def get_employees(db:AsyncSession = Depends(get_db), user:str = Depends(get_current_user)):
    return await crud.get_employees(db)


@router.get("/employees/{id}",response_model=EmployeeResponse)
async def get_employee(id:int, db:AsyncSession = Depends(get_db)):
    emp = await crud.get_employee(db,id)
    if not emp:
        raise HTTPException(status_code=404 ,detail="User Not Found")
    return emp


# update Employee 
@router.put("/employees/{id}", response_model=EmployeeResponse)
async def update_employee(id:int , data:EmployeeCreate ,db:AsyncSession =Depends(get_db)):
    emp = await crud.update_employee(db ,id ,data)
    if not emp:
        raise HTTPException(status_code=404 ,detail="User Not Found")
    return emp


@router.delete("/employees/{id}")
async def delete_employee(id:int, db:AsyncSession = Depends(get_db)):
    emp = await crud.delete_employee(db ,id)
    if not emp:
        raise HTTPException(status_code=404 ,detail="User Not Found")
    return {"Message":"User Deleted !"}