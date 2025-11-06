from fastapi import FastAPI, APIRouter, HTTPException, status, Depends
from fastapi.testclient import TestClient
from pydantic import BaseModel, create_model

import requests
import routers

#Самый простой вариант - просто отправить запрос и посмотреть ответ
url = "http://127.0.0.1:8000/users/sign_up"
data = {
    "name": "Test",
    "surname": "User",
    "age": 25,
    "email": "user1@server.com",
    "password": "Str0ngPassw0rd"
}

response = requests.post(url, json=data)
print(f"Status: {response.status_code}")
print(f"Response: {response.text}")