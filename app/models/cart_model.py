from pydantic import BaseModel
from typing import List

class CartItem(BaseModel):

    product_name: str

    quantity: int


class CartRequest(BaseModel):

    username: str

    items: List[CartItem]