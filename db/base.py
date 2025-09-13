from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Mapped, mapped_column, DeclarativeBase

engine = create_engine('sqlite:///dev.db', echo=True)

class Base(DeclarativeBase):
    pass

Session = sessionmaker(bind=engine)
