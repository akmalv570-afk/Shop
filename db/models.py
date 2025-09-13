from sqlalchemy import Integer, String, DateTime, func, Double, ForeignKey, Column, inspect
from sqlalchemy.orm import declarative_mixin, relationship
from datetime import datetime
from db.base import *

@declarative_mixin
class PrimaryKeyMixin:
    id: Mapped[int] = mapped_column(Integer, primary_key=True)

@declarative_mixin
class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(DateTime,server_default=func.now())

@declarative_mixin
class ReprMixin:
    def __repr__(self):
        mapper = inspect(self.__class__)
        attrs = []
        for column in mapper.columns:
            value = getattr(self, column.name)
            attrs.append(f"{column.name}={value!r}")
        return f"<{self.__class__.__name__}({', '.join(attrs)})>"


class Category(Base,PrimaryKeyMixin,TimestampMixin,ReprMixin):
    __tablename__= "categories"

    nomi:Mapped[str] = mapped_column(String)
    products = relationship("Product", back_populates="category")

class Product(Base,PrimaryKeyMixin,TimestampMixin,ReprMixin):
    __tablename__ = "products"

    nomi:Mapped[str] = mapped_column(String)
    narxi:Mapped[float] = mapped_column(Double)
    image_url:Mapped[str] = mapped_column(String,nullable=True)
    category_id = Column(Integer,ForeignKey("categories.id"))
    category = relationship("Category", back_populates="products")

