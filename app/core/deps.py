from fastapi import Depends ,HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt 
from app.core.jwt import SECRET_KEY ,ALGORITHM

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

async def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        print("TOKEN PAYLOAD:", payload) 
        return payload   # ✅ return full data
    except:
        raise HTTPException(status_code=401, detail="Invalid Token")
    

def require_roles(allowed_roles: list):
    async def role_checker(user: dict = Depends(get_current_user)):
        if user.get("role") not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail=f"Access denied. Allowed roles: {allowed_roles}"
            )
        return user
    return role_checker