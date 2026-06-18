from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str
    redis_url: str = "redis://localhost:6379/0"
    invoice_date_column: str = "created_at"
    invoice_total_column: str = "total"
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    report_to: str = ""

    class Config:
        env_file = ".env"


settings = Settings()