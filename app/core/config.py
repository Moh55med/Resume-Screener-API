from pydantic_settings import BaseSettings 
from pydantic import ConfigDict



class Settings(BaseSettings):
    app_name: str = "Resume Screener API"
    debug: bool = True
    database_url: str = "sqlite:///./resumescreener.db"
    openai_api_key: str
    model_config = ConfigDict(env_file=".env")  
    
settings = Settings()

