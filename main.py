from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from database.connection import init_db

from users.routers import user_router
from events.routers import event_router

from users.routers import users

import uvicorn







from fastapi.testclient import TestClient
#from core.config import settings - fix this quest
app = FastAPI(title="ART",version="0.1.0")


app.include_router(user_router, prefix="/user")
app.include_router(event_router, prefix="/event")


@app.on_event("startup")
async def on_startup():
    await init_db()


# @app.get("/")
# def get_look():
#     return ("see ittt")


@app.get("/users")
def get_watch_users():
    return users


@app.get("/")
async def home():
    return RedirectResponse(url="/event/")


if __name__ == "__main__":
    import uvicorn
    #uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
    uvicorn.run("main:app", reload=True)


