from fastapi import FastAPI, APIRouter, HTTPException, status, Depends

from fastapi.testclient import TestClient
from pydantic import BaseModel, create_model
from typing import Type, TypeVar, Generic, List, Optional, Any
from abc import ABC, abstractmethod
import inspect
from typing import Optional


users = {}


class User(BaseModel):
    email: str
    password: str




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

@user_router.post("/sign_up")
async def create_users(user: User) -> dict:
    if user.email in users:
        raise HTTPException(
            status_code = status.HTTP_409_CONFLICT,
            detail = "User with supplied username exists"
        )
    users[user.email] = user
    return {
     "message": "User successfully registered!"
     }


@user_router.post("/sign_in")
async def add_users(user: User) -> dict:
    if user.email not in users:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User does not exists"
        )
    if users[user.email].password != user.password:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="wrong password"
        )
    return {
        "message": "User successfully signed!"
    }









