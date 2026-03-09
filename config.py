from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    mysql_host: str
    mysql_port: int
    mysql_user: str
    mysql_pass: str
    mysql_db: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()  # pyright: ignore[]
