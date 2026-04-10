from fastapi import APIRouter ,Depends ,HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import get_db
from app.schemas.employee import EmployeeCreate , EmployeeResponse
from app.crud import employee_Crud as crud
from app.core.deps import get_current_user, require_roles
router = APIRouter()

@router.post("/employees",response_model=EmployeeResponse)
async def create_employee(data:EmployeeCreate ,db: AsyncSession = Depends(get_db), user:dict = Depends(require_roles(["user"]))):
    return await crud.create_employee(db,data)


@router.get("/employees", response_model=list[EmployeeResponse])
async def get_employees(db:AsyncSession = Depends(get_db), user:dict = Depends(require_roles(["admin","user","manager"]))):
    return await crud.get_employees(db)


@router.get("/employees/{id}",response_model=EmployeeResponse)
async def get_employee(id:int, db:AsyncSession = Depends(get_db) , user:dict = Depends(require_roles(["admin","manager"]))):
    emp = await crud.get_employee(db,id)
    if not emp:
        raise HTTPException(status_code=404 ,detail="User Not Found")
    return emp



# update Employee 
@router.put("/employees/{id}", response_model=EmployeeResponse)
async def update_employee(id:int , data:EmployeeCreate ,db:AsyncSession =Depends(get_db), user:dict = Depends(require_roles(["manager"]))):
    emp = await crud.update_employee(db ,id ,data)
    if not emp:
        raise HTTPException(status_code=404 ,detail="User Not Found")
    return emp


@router.delete("/employees/{id}")
async def delete_employee(id:int, db:AsyncSession = Depends(get_db), user:dict = Depends(require_roles(["manager"]))):
    emp = await crud.delete_employee(db ,id)
    if not emp:
        raise HTTPException(status_code=404 ,detail="User Not Found")
    return {"Message":"User Deleted !"}