from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None


class UserCreate(UserBase):
    password: str = Field(..., min_length=8)


class UserOut(UserBase):
    id: int
    created_at: datetime
    
    class Config:
        orm_mode = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class MoodBase(BaseModel):
    mood_score: float = Field(..., ge=0.0, le=1.0)
    description: Optional[str] = None


class MoodCreate(MoodBase):
    pass


class MoodOut(MoodBase):
    id: int
    created_at: datetime
    user_id: int
    
    class Config:
        orm_mode = True


class ChatBase(BaseModel):
    message: str = Field(..., min_length=1)


class ChatCreate(ChatBase):
    pass


class ChatOut(ChatBase):
    id: int
    response: str
    created_at: datetime
    user_id: int
    
    class Config:
        orm_mode = True