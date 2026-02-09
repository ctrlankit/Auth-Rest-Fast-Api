from app.core.database import get_db
from app.models.user_model import User
from app.schemas.user_schema import UserCreate, UserResponse
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.utils.response import success, error, successfully_created, bad_request
from app.utils.auth import hash_password, verify_password
from fastapi import Request
from fastapi.security import OAuth2PasswordRequestForm
from app.core.security import create_access_token, create_refresh_token,save_access_token,save_refresh_token
from fastapi.encoders import jsonable_encoder

router = APIRouter()


@router.post("/create")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    try:
        ##check email already exist##
        user_exist = db.query(User).filter(User.email == user.email).first()
        if user_exist:
            return bad_request("User already exist")

        ## check phone already exist##
        user_exist = db.query(User).filter(User.phone == user.phone).first()
        if user_exist:
            return bad_request("User already exist")

        ## create user ##
        new_user = User(
            email=user.email, phone=user.phone, password=hash_password(user.password)
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return successfully_created("User created successfully")
    except Exception as e:
        print("An exception occurred:router/user_auth_router.py/create_user", e)
        return error("Whoops ! look like something went wrong")


@router.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    try:
        user = db.query(User).filter(User.email == form.username).first()
        if not user or not verify_password(form.password, user.password):
            raise HTTPException(status_code=401, detail="Invalid credentials")

        access_token = create_access_token({"sub": user.id})
        refresh_token = create_refresh_token({"sub": user.id})
        
        ## save tokens ##
        if access_token and refresh_token:
            save_access_token(user.id, access_token, db)
            save_refresh_token(user.id, refresh_token, db) 
        
        return success(
            jsonable_encoder(
                {
                    "user": UserResponse.model_validate(user),
                    "access_token": access_token,
                    "refresh_token": refresh_token,
                }
            ),
            "User logged in successfully",
        )
    except Exception as e:
        print("An exception occurred:router/user_auth_router.py/login", e)
        return error("Whoops ! look like something went wrong")
