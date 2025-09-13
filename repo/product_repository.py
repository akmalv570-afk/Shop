from fastapi import HTTPException

from db.base import Session
from db.models import Product, Category
from schemas.product_schemas import ProductBase

def add_product(product: ProductBase):
    with Session() as session:
        category = session.query(Category).filter_by(id=product.category_id).first()
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")

        product_db = Product(**product.model_dump())
        session.add(product_db)
        session.commit()
        session.refresh(product_db)
        return product_db


def get_all_product():
    with Session() as session:
      return  session.query(Product).all()

