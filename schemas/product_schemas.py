from datetime import datetime

from pydantic import BaseModel

from schemas.category_schemas import CategoryResponse


class ProductBase(BaseModel):
    nomi: str
    narxi:int
    image_url:str | None
    category_id:int

class ProductCreate(ProductBase):
    pass

class ProductUpdate(ProductBase):
    pass

class ProductResponce(ProductBase):
    id:int
    created_at:datetime
