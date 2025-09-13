from datetime import datetime

from pydantic import BaseModel

class CategoryBase(BaseModel):
    nomi:str

class CategoryResponse(CategoryBase):
    id:int
    created_at:datetime


class CategoryUpdate(CategoryBase):
    pass

class CategoryCreate(CategoryBase):
    pass


