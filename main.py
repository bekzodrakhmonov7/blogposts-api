from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException, Query, status
from sqlmodel import Session, select, or_, col
from models import (
    Post,
    PostBase,
    PostResponse,
    PostUpdate,
    engine,
    create_db_and_tables,
)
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


@app.post("/posts", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
def create_post(post: PostBase, session: SessionDep):
    post_db = Post.model_validate(post)
    session.add(post_db)
    session.commit()
    session.refresh(post_db)
    return post_db


@app.get("/posts/", response_model=list[PostResponse])
def get_posts(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
    term: str | None = None,
):
    statement = select(Post)

    if term:
        search_pattern = f"%{term}%"
        statement = statement.where(
            or_(
                col(Post.title).ilike(search_pattern),
                col(Post.category).ilike(search_pattern),
                col(Post.content).ilike(search_pattern),
            )
        )

    statement = statement.offset(offset).limit(limit)

    posts = session.exec(statement).all()
    return posts


@app.get("/posts/{post_id}", response_model=PostResponse)
def get_post(post_id: int, session: SessionDep):
    post = session.get(Post, post_id)
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Post not found"
        )

    return post


@app.put("/posts/{post_id}", response_model=PostResponse)
def update_post(post_id: int, post: PostUpdate, session: SessionDep):
    post_db = session.get(Post, post_id)
    if not post_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Post not found"
        )
    post_data = post.model_dump(exclude_unset=True)
    post_db.sqlmodel_update(post_data)
    session.add(post_db)
    session.commit()
    session.refresh(post_db)
    return post_db


@app.delete("/posts/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(post_id: int, session: SessionDep):
    post_db = session.get(Post, post_id)
    if not post_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Post not found"
        )
    session.delete(post_db)
    session.commit()
    return {"success": True}
