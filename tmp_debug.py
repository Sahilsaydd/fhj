import asyncio
import os
import sys

sys.path.insert(0, os.getcwd())

from app.api.auth import register
from app.schemas.user import UserCreate
from app.db.database import SessionLocal

async def main():
    async with SessionLocal() as db:
        u = UserCreate(email='sahil@gmail.com', password='Sahii@124')
        print('User object created:', u)
        res = await register(u, db)
        print('Result:', res)

if __name__ == '__main__':
    asyncio.run(main())
