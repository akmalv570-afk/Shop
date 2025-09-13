from typing import List
from fastapi import APIRouter
from repo import product_repository
from schemas.product_schemas import ProductResponce, ProductBase
router = APIRouter()

@router.post("/products", response_model=ProductResponce)
def add_product(product:ProductBase):
    return product_repository.add_product(product)

@router.get("/products", response_model=List[ProductResponce])
def get_all_products():
    return product_repository.get_all_product()