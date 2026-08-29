"""Engine configuration settings."""

import os
from dotenv import load_dotenv

load_dotenv()

# Ollama Configuration
OLLAMA_BASE_URL = os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')
OLLAMA_EXTRACT_MODEL = os.getenv('OLLAMA_EXTRACT_MODEL', 'mistral')
OLLAMA_REASONING_MODEL = os.getenv('OLLAMA_REASONING_MODEL', 'llama3.1')

# Knowledge Base Configuration
KB_PATH = os.getenv('KB_PATH', 'data/knowledge_base')
LOG_PATH = os.getenv('LOG_PATH', 'data/logs')

# Scholar Configuration
SCHOLAR_MAX_RESULTS = int(os.getenv('SCHOLAR_MAX_RESULTS', 10))
