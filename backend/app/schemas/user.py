from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

# Base schema for common fields
class UserBase(BaseModel):
    email: EmailStr
    
# Schema for user creation
class UserCreate(UserBase):
    password: str # Plain password for creation

# Schema for user response
class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True  # To work with ORM objects

# Schema for user update
class UserLogin(BaseModel):
    email: EmailStr
    password: str  # Plain password for login

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    email: Optional[str] = None