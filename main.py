from fastapi import Depends, FastAPI
from sqlmodel import Session, select, select
from models import create_db_and_tables, engine, User
from typing import Annotated

app = FastAPI()

def get_session():
    with Session(engine) as session:
        yield session

# Use Annotated for type hinting the dependency
SessionAnnotated = Annotated[Session, Depends(get_session)]

@app.on_event("startup")
def on_startup():
    create_db_and_tables()


@app.post("/users/")
def create_user(user: User, session: SessionAnnotated):
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

@app.get("/users/")
def read_users(session: SessionAnnotated):
    statement = select(User)
    users = session.exec(statement).all()
    return users

@app.get("/users/{user_id}")
def read_user(user_id: int, session: SessionAnnotated):
    user = session.get(User, user_id)
    if user is None:
        return {"error": "User not found"}
    return user