from sqlmodel import SQLModel, Field, Column, Integer, String, ForeignKey, Relationship
from typing import List, Optional
from enum import Enum
from pydantic import field_validator



class UserBase(SQLModel):

    email: str = Field(sa_column=Column(String, unique=True, index=True))
    first_name: str = Field(nullable=False)
    last_name: str | None = Field(default=None)

    
    
class User(UserBase, table=True):
    __tablename__ = "users"
    id: int | None = Field(default=None, primary_key=True)

 
class UserCreate(UserBase):
    pass

class UserRead(User):
    id: int
    
class UserUpdate(SQLModel):
    email: str | None = None
    first_name: str | None = None
    last_name: str | None = None
   


    @field_validator("first_name", "email")
    @classmethod
    def name_not_null(cls, v, info):
        # the key "first_name" not None/null.
        if v is None:
            raise ValueError(f"{info.field_name} cannot be null")
        return v
    
    


class Game(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
