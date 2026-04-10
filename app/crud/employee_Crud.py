from sqlalchemy import select
from app.models.employee import Employee

async def create_employee(db,data):
    emp = Employee(**data.dict())
    print(f"New User Is Created : {emp}")
    db.add(emp)
    await db.commit()
    await db.refresh(emp)
    return emp

async def get_employees(db):
    result = await db.execute(select(Employee))
    print(f"Fetch All Employee : {result}")
    
    return result.scalars().all()


async def get_employee(db, id):
    return  await db.get(Employee ,id)


## wRITE A FUNCTION TO UPDATE EMPLOYEE
async def update_employee(db, id , data):
    emp = await db.get(Employee ,id)
    if not emp: 
        return None
    emp.name = data.name
    emp.age = data.age
    emp.department = data.department
    emp.email = data.email
    await db.commit()
    await db.refresh(emp)
    return emp

async def delete_employee(db, id):
    emp = await db.get(Employee, id)
    if not emp:
        return None
    await db.delete(emp)
    await db.commit()
    return emp