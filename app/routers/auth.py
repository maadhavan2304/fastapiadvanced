from fastapi import APIRouter
from datetime import datetime, timedelta
from jose import jwt

router = APIRouter()

SECRET_KEY = "secret"
ALGORITHM = "HS256"

@router.post("/login")
def login():
    payload = {"sub": "admin", "exp": datetime.utcnow() + timedelta(hours=1)}
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return {"access_token": token}
