from fastapi import FastAPI
from app.api.v1.router import api_v1_router
from fastapi_pagination import add_pagination

app = FastAPI(
  title="Ecommerce API",
  description="This is an API for bulding the Python and Fast API",
  version="1.0.0"
)

app.include_router(api_v1_router)
add_pagination(app)

@app.get('/')
async def home():
  return {
    "message": "Welcome o the electronic ecommerce project API"
  }