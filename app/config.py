from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="forbid",
    )

    database_url: str

    redis_url: str

    deribit_test_url: str = "wss://test.deribit.com/ws/api/v2"
    deribit_prod_url: str = "wss://www.deribit.com/ws/api/v2"
    deribit_use_testnet: bool = True

    celery_broker_url: str
    celery_result_backend: str

    app_debug: bool = False
    app_title: str = "Deribit Crypto Tracker"


settings = Settings()
