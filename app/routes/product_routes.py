from fastapi import APIRouter
from app.services.product_service import list_products

router = APIRouter()

@router.get("/products")
def products():

    return list_products()