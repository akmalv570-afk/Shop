from db.base import Session
from db.models import Category
from schemas.category_schemas import CategoryCreate


def add_category(category:CategoryCreate):
    with Session() as session:
        category_db = Category(nomi=category.nomi)
        session.add(category_db)
        session.commit()
        session.refresh(category_db)
        return category_db

def get_all_category():
    with Session() as session:
        session.query(Category).all()