from fastapi import APIRouter
from app.models.auth_model import SignupRequest, SigninRequest
from app.services.auth_service import signup_user, signin_user

router = APIRouter()

@router.post("/signup")
def signup(data: SignupRequest):

    return signup_user(data)


@router.post("/signin")
def signin(data: SigninRequest):

    return signin_user(data)