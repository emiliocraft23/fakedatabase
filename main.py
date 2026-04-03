from typing import Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlmodel import SQLModel, Field, create_engine, Session, select
from passlib.context import CryptContext

app = FastAPI(title="Simple Login API")

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

DATABASE_URL = "sqlite:///./database.db"
engine = create_engine(DATABASE_URL, echo=False)


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True)
    hashed_password: str


class LoginRequest(BaseModel):
    username: str
    password: str


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(engine)


def create_default_user() -> None:
    with Session(engine) as session:
        statement = select(User).where(User.username == "alice")
        user = session.exec(statement).first()
        if not user:
            alice = User(username="alice", hashed_password=get_password_hash("secret"))
            session.add(alice)
            session.commit()


@app.on_event("startup")
def on_startup() -> None:
    create_db_and_tables()
    create_default_user()


@app.post("/login")
def login(data: LoginRequest):
    with Session(engine) as session:
        statement = select(User).where(User.username == data.username)
        user = session.exec(statement).first()
        if not user or not verify_password(data.password, user.hashed_password):
            raise HTTPException(status_code=401, detail="Invalid username or password")
        return {"success": True, "message": "Login successful", "user": {"id": user.id, "username": user.username}}


@app.get("/")
def read_root():
    return {"message": "Simple Login API. POST /login with username and password."}
