from typing import Annotated
from fastapi import Depends, FastAPI
from sqlmodel import Session, select
from models import Post, engine, create_db_and_tables
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting server")
    create_db_and_tables()

    yield

    print("Stopping server")


app = FastAPI(lifespan=lifespan)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


@app.post("/posts")
def create_post(post: Post, session: SessionDep) -> Post:
    session.add(post)
    session.commit()
    session.refresh(post)
    return post
