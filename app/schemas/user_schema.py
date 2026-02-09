from pydantic import BaseModel, Field, field_validator, EmailStr
from uuid import UUID
import re
from typing import Optional
from datetime import datetime


class UserCreate(BaseModel):
    email: EmailStr
    username: Optional[str] = Field(..., min_length=3, max_length=50)
    phone: str = Field(..., min_length=10, max_length=15)
    password: str = Field(..., min_length=8, max_length=72)

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v):
        pattern = r"^[6-9]\d{9}$"  # Indian mobile numbers
        if not re.match(pattern, v):
            raise ValueError("Invalid phone number")
        return v


class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=72)


class UserResponse(BaseModel):
    id: int
    uuid: str
    username: Optional[str]
    email: str
    phone: str
    created_at: datetime

    class Config:
        from_attributes = True
