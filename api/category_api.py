from typing import List

from fastapi import  APIRouter

from db.models import Product, Category
from schemas.category_schemas import CategoryCreate, CategoryResponse
from repo import categoty_repository

router = APIRouter()


@router.post("/categories", response_model=CategoryResponse )
def add_category(category: CategoryCreate):
    return categoty_repository.add_category(category)

@router.get("/categories", response_model=List[CategoryResponse])
def get_all_categories():
    categories = categoty_repository.get_all_category()
    return categories

