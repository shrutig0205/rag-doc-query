import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # Google API Configuration
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    
    # Model Configuration
    GEMINI_MODEL = "gemini-2.0-flash"
    EMBEDDING_MODEL = "models/embedding-001"
    
    # RAG Configuration
    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200
    RETRIEVAL_K = 5  # Number of chunks to retrieve
    
    # LLM Configuration
    TEMPERATURE = 0.3
    
    @classmethod
    def validate_config(cls):
        """Validate that required configuration is present"""
        if not cls.GOOGLE_API_KEY:
            raise ValueError(
                "GOOGLE_API_KEY environment variable is required. "
                "Please set it in your .env file or environment."
            )
        return True