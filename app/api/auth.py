from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.deps import get_current_user, require_roles
from app.db.database import get_db
from app.schemas.user import UserCreate
from app.models.user import User
from app.core.security import hash_password, verify_password
from app.core.jwt import Create_token
from sqlalchemy.future import select

router = APIRouter()


@router.post("/register")
async def register(user: UserCreate, db: AsyncSession = Depends(get_db)):

    # ✅ Check if user already exists
    result = await db.execute(select(User).where(User.email == user.email))
    existing_user = result.scalar_one_or_none()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # ✅ Create new user
    new_user = User(
        email=user.email,
        password=hash_password(user.password),
        role=user.role
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    return {"message": "User Registered Successfully"}

@router.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.email == form_data.username))
    db_user = result.scalar_one_or_none()
    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid Credentials")
    if not verify_password(form_data.password, db_user.password):
        raise HTTPException(status_code=400, detail="Invalid Credentials")

    token = Create_token({"sub": db_user.email , "role": db_user.role})
    return {"access_token": token, "token_type": "bearer"}

@router.get("/GetUser")
async def get_user(db:AsyncSession = Depends(get_db) , user:dict = Depends(require_roles(["admin"]))):
    result = await db.execute(select(User))
    users = result.scalars().all()
    return users


