import uvicorn
from fastapi import FastAPI
from db.base import Base, engine
from api import product_api,category_api

Base.metadata.create_all(engine)

app = FastAPI()
app.include_router(product_api.router)
app.include_router(category_api.router)

if __name__ == '__main__':
    uvicorn.run(app, port=8000)