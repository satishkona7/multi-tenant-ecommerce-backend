from fastapi import APIRouter
from app.models.order_model import CheckoutRequest
from app.services.order_service import checkout, get_orders

router = APIRouter()

@router.post("/checkout")
def place_order(data: CheckoutRequest):

    return checkout(data)


@router.get("/orders/{username}")
def orders(username: str):

    return get_orders(username)