"""Chat summarization logic."""
import json
from llm_client import OpenRouterClient


class Summarizer:
    """Summarizes chat messages using LLM."""
    
    def __init__(self):
        self.client = OpenRouterClient()
    
    def summarize(self, messages):
        """Summarize list of message dicts."""
        if not messages:
            raise ValueError("No messages to summarize")
        
        # Format messages for prompt
        chat_text = "\n".join([
            f"[{msg['sender']}] {msg['message']}" 
            for msg in messages
        ])
        
        prompt = f"""You are a helpful assistant that summarizes chat conversations.

Please summarize the following chat messages and respond with ONLY a JSON object in this exact format (no markdown, no code blocks):

{{"summary": "A brief 1-2 sentence summary of the conversation", "key_points": ["first key point", "second key point", "third key point"]}}

Chat messages:
{chat_text}

Remember: Respond with ONLY the JSON object, nothing else."""
        
        # Call LLM
        response = self.client.chat_completion([
            {"role": "user", "content": prompt}
        ])
        
        # Parse JSON response
        try:
            # Try to extract JSON if wrapped in markdown
            if "```json" in response:
                response = response.split("```json")[1].split("```")[0].strip()
            elif "```" in response:
                response = response.split("```")[1].split("```")[0].strip()
            
            result = json.loads(response)
            
            # Validate structure
            if "summary" not in result or "key_points" not in result:
                raise ValueError("Invalid response structure")
            
            return result
            
        except (json.JSONDecodeError, ValueError) as e:
            raise Exception(f"Failed to parse LLM response: {str(e)}\nResponse: {response}")
