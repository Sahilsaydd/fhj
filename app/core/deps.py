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
    

async def require_admin(user: dict = Depends(get_current_user)):
    if(user.get("role")!="admin"):
        raise HTTPException(status_code=403 , detail="Admin Accesss Required")
    return user