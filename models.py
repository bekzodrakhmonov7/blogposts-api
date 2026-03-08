from datetime import datetime
from sqlmodel import JSON, Column, Field, SQLModel, func, create_engine
from config import settings


class Post(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    content: str | None
    category: str
    tags: list[str] = Field(default_factory=list, sa_column=Column(JSON))
    created_at: datetime | None = Field(
        default=None, sa_column_kwargs={"server_default": func.now()}
    )
    updated_at: datetime | None = Field(
        default=None,
        sa_column_kwargs={"server_default": func.now(), "onupdate": func.now()},
    )


mysql_url = f"mysql+pymysql://{settings.mysql_user}:{settings.mysql_pass}@{settings.mysql_host}:{settings.mysql_port}/{settings.mysql_db}"
engine = create_engine(url=mysql_url)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
