from sqlmodel import Field, SQLModel, create_engine, Session, select
from typing import Optional
from datetime import datetime


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str
    email: str
    created_at: Optional[str] = Field(default_factory=lambda: str(datetime.now()))

# Database connection URL (SQLite in this case)
SQLALCHEMY_DATABASE_URL = "sqlite:///./sql_app.db"

# Create the SQLAlchemy engine
# connect_args={"check_same_thread": False} is needed for SQLite with multiple threads
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)