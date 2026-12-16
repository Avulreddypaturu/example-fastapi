
from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from typing import Annotated, Optional



class PostBase(BaseModel):
    title: str
    content: str  
    published: bool = True  
    rating:Optional[int] = None

class postCreate(PostBase):
    pass
class UserOut(BaseModel):
    email: EmailStr
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class Post(PostBase):  
    id: int
    owner_id: int 
    created_at: datetime
    owner: Optional['UserOut'] = None  # Use forward reference for UserOut
    model_config = ConfigDict(from_attributes=True)

class PostOut(BaseModel):
    Post: Post
    votes: int

    class Config:
        orm_mode = True


class UserCreate(BaseModel):
    email: EmailStr
    password: str
    created_at: Optional[datetime] = None


class UserLogin(BaseModel):
    email: EmailStr
    password: str
class Token(BaseModel):
    access_token: str
    token_type: str
class TokenData(BaseModel):
    id: Optional[int] = None

class Vote(BaseModel):
    post_id: int
    dir: Annotated[int, Field(ge=0, le=1)]