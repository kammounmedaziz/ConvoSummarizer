"""Configuration for Chat Summarization project."""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv(override=True)

# OpenRouter API Configuration
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL_ID = os.getenv("MODEL_ID", "mistralai/mistral-7b-instruct:free")

# API settings
MAX_TOKENS = 1000
TEMPERATURE = 0.7

def get_api_key():
    """Get API key or raise error if not set."""
    if not OPENROUTER_API_KEY:
        raise ValueError("OPENROUTER_API_KEY not set in .env file")
    return OPENROUTER_API_KEY
