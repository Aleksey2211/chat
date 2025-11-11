from database.base import Base
from sqlalchemy import ARRAY, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from pydantic import BaseModel
from pydantic import EmailStr

class SignInUser(BaseModel):
    email: EmailStr
    password: str


class SignUpUser(SignInUser):
    pass



class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(32), unique=True)
    password: Mapped[str] = mapped_column(String(56))


class TokenResponse(BaseModel):
    access_token: str
    token_type: str