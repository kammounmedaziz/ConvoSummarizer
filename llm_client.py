"""OpenRouter API client."""
import requests
import time
import json
import config


class OpenRouterClient:
    """Client for OpenRouter API."""
    
    def __init__(self):
        self.api_key = config.get_api_key()
        self.model = config.MODEL_ID
        self.api_url = "https://openrouter.ai/api/v1/chat/completions"
    
    def chat_completion(self, messages, temperature=None, max_tokens=None):
        """Send chat completion request to OpenRouter."""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:7860",
            "X-Title": "Chat Summarizer"
        }
        
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature or config.TEMPERATURE,
            "max_tokens": max_tokens or config.MAX_TOKENS
        }
        
        # Retry logic
        for attempt in range(4):
            try:
                print(f"Sending request to OpenRouter (attempt {attempt + 1})...")
                response = requests.post(
                    self.api_url,
                    headers=headers,
                    json=payload,
                    timeout=30
                )
                print(f"Response status: {response.status_code}")
                
                if response.status_code == 200:
                    data = response.json()
                    print(f"API Response: {data}")  # Debug
                    content = data["choices"][0]["message"]["content"]
                    if not content or not content.strip():
                        raise Exception(f"Empty response from API. Full response: {data}")
                    return content
                elif response.status_code >= 500 and attempt < 3:
                    print(f"Server error {response.status_code}, retrying...")
                    time.sleep(2 ** attempt)
                    continue
                else:
                    print(f"API Error: {response.status_code} - {response.text}")
                    raise Exception(f"API error {response.status_code}: {response.text}")
                    
            except requests.exceptions.RequestException as e:
                if attempt < 3:
                    time.sleep(2 ** attempt)
                    continue
                raise Exception(f"Request failed: {str(e)}")
        
        raise Exception("Max retries exceeded")
