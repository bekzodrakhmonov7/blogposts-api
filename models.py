from datetime import datetime
from sqlmodel import JSON, Column, Field, SQLModel, func, create_engine
from config import settings


class PostBase(SQLModel):
    title: str
    content: str | None
    category: str

    tags: list[str] = Field(default_factory=list, sa_column=Column(JSON))


class Post(PostBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    created_at: datetime | None = Field(
        default=None, sa_column_kwargs={"server_default": func.now()}
    )
    updated_at: datetime | None = Field(
        default=None,
        sa_column_kwargs={"server_default": func.now(), "onupdate": func.now()},
    )


class PostUpdate(SQLModel):
    title: str | None = None
    content: str | None = None
    category: str | None = None
    tags: list[str] | None = Field(default_factory=list, sa_column=Column(JSON))


class PostResponse(SQLModel):
    id: int
    title: str
    content: str | None
    category: str
    tags: list[str]
    created_at: datetime | None
    updated_at: datetime | None


mysql_url = f"mysql+pymysql://{settings.mysql_user}:{settings.mysql_pass}@{settings.mysql_host}:{settings.mysql_port}/{settings.mysql_db}"
engine = create_engine(url=mysql_url)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
