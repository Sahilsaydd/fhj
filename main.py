from fastapi import FastAPI
from app.api import employee_api
from app.db.database import engine
from app.models.employee import Base
from app.api import auth

app = FastAPI()

app.include_router(auth.router)
app.include_router(employee_api.router)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)