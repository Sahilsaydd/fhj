from  jose import jwt
from datetime import datetime , timedelta

SECRET_KEY = "my_secret_key_1234"
ALGORITHM = "HS256"


def Create_token(data:dict):
    to_encode = data.copy()
    expire = datetime.utcnow()+ timedelta(minutes=30)
    # if Time is expired then token will not work 
    #and print the massage "Token Expired"
    print("Token will expire at:", expire)
    to_encode.update({"exp":expire ,"role":data.get("role")})
    return jwt.encode(to_encode , SECRET_KEY , algorithm=ALGORITHM)


