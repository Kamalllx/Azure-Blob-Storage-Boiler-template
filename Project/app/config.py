import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    # Azure Storage Settings
    azure_storage_connection_string: str
    azure_storage_container: str = "uploads"
    
    # FastAPI Settings
    app_name: str = "Azure Blob Storage API"
    debug: bool = False
    
    class Config:
        env_file = ".env"

settings = Settings()