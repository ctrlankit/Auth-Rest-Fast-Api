from datetime import datetime, timedelta
from jose import jwt
import os
from dotenv import load_dotenv
from app.models.auth_refresh_token_model import AuthRefreshToken
from app.models.auth_acess_token_model import AuthAccessToken
from app.core.database import get_db
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

## Load env variables
load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_DAYS = int(os.getenv("ACCESS_TOKEN_EXPIRE_DAYS"))
REFRESH_TOKEN_EXPIRE_DAYS = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS"))
print("REFRESH =", repr(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS")))

## Create access token ##
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now() + timedelta(days=ACCESS_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

## Create refresh token ##
def create_refresh_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


## save refresh token ##
def save_refresh_token(
    client_id: int, refresh_token: str, db: Session):
    refresh_token = AuthRefreshToken(
        client_id=client_id,
        refresh_token=refresh_token,
        is_revoked=False,
        expires_at=datetime.now() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS),
    )
    db.add(refresh_token)
    db.commit()
    db.refresh(refresh_token)
    return refresh_token

## save access token ##
def save_access_token(client_id: int, access_token: str, db: Session):
    access_token = AuthAccessToken(
        client_id=client_id,
        access_token=access_token,
        is_revoked=False,
        expires_at=datetime.now() + timedelta(days=ACCESS_TOKEN_EXPIRE_DAYS),
    )
    db.add(access_token)
    db.commit()
    db.refresh(access_token)
    return access_token
