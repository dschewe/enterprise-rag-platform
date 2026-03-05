
from pydantic_settings import BaseSettings
class Settings(BaseSettings):
    qdrant_url:str="http://localhost:6333"
    qdrant_collection:str="docs"
    openai_api_key:str=""
settings=Settings()
