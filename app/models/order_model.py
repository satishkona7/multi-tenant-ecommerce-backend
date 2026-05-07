from pydantic import BaseModel

class CheckoutRequest(BaseModel):

    username: str