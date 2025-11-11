from fastapi import FastAPI, APIRouter, HTTPException, status, Depends
from sqlalchemy.ext.asyncio.session import AsyncSession
from sqlalchemy import select
from database.connection import get_session
from models.users import User, SignInUser, SignUpUser
from models.users import TokenResponse
from auth.hash_password import HashPassword
from fastapi.security import OAuth2PasswordRequestForm
from auth.jwt_handler import create_access_token

hash_password = HashPassword()


users = {}
#
#
# class User(BaseModel):
#     email: str
#     password: str




user_chek = {"name": "John", "surname": "Qwer", "age": 21,
              "email": "qwerty@mail.ru", "password": "yes"
}


#users['id_1'] = user_chek
# user2 = {"name": "Alina", "surname": "Pope", "age": 11, "@mail": "asay@mail.ru"}
# user3 = {"name": "Olga", "surname": "Nix", "age": 91, "@mail": "old@mail.com"}

# user_1 = User(**user_chek)



user_router = APIRouter( tags=["User"])



# @user_router.get("/users/")
# async def read_users() -> list:
#     return [{"username": "user1"}, {"username": "user2"}]

@user_router.post("/signup")
async def sign_user_up(data: SignUpUser,
session: AsyncSession = Depends(get_session)) -> dict:
    statement = select(User).where(User.email == data.email)
    result = await session.execute(statement)
    user = result.scalar()
    if user:
        raise HTTPException(
            status_code = status.HTTP_409_CONFLICT,
            detail = "User with supplied username exists"
        )
    user = User(**data.model_dump())
    hashed_password = hash_password.create_hash(data.password)
    user.password = hashed_password
    session.add(user)
    await session.commit()
    await session.refresh(user)

    return {
     "message": "User successfully registered!"
     }


@user_router.post("/signin")
async def sign_user_in(data: OAuth2PasswordRequestForm = Depends(),
session: AsyncSession = Depends(get_session),) -> TokenResponse | dict:
    statment = select(User).where(User.email == data.email)
    result = await session.execute(statment)
    user = result.scalar()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User does not exists"
        )
    if not hash_password.verify_hash(data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="wrong password"
        )
    # return {
    #     "message": "User successfully signed!"
    # }
    access_token = create_access_token(data.username)
    return {"access_token": access_token, "token_type": "Bearer"}









