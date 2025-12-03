# Chat Summarization AI

Summarize chat messages using OpenRouter LLM with a Gradio web interface.

## Setup

1. Copy `.env.example` to `.env` and add your OpenRouter API key:
```
OPENROUTER_API_KEY=sk-or-v1-your-key-here
MODEL_ID=mistralai/mistral-7b-instruct:free
```

2. Install dependencies (if needed):
```powershell
pip install -r requirements.txt
```

## Usage

Run the Gradio app:
```powershell
python app.py
```

Then paste your chat messages as JSON:
```json
[
  {"sender": "Alice", "message": "Hello!"},
  {"sender": "Bob", "message": "Hi there!"}
]
```

## Project Structure

- `config.py` - Configuration and environment variables
- `llm_client.py` - OpenRouter API client
- `summarizer.py` - Summarization logic
- `app.py` - Gradio web interface
