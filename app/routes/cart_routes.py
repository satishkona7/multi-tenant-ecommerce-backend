from fastapi import APIRouter
from app.models.cart_model import CartRequest
from app.services.cart_service import add_to_cart

router = APIRouter()

@router.post("/cart")
def cart(data: CartRequest):

    return add_to_cart(data)