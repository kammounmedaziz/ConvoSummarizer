"""Gradio web interface for chat summarization."""
import json
import gradio as gr
from summarizer import Summarizer


def summarize_chat(json_input):
    """Process JSON input and return summary."""
    try:
        # Parse JSON
        messages = json.loads(json_input)
        
        # Validate format
        if not isinstance(messages, list):
            return "Error: Input must be a JSON array", ""
        
        for msg in messages:
            if not isinstance(msg, dict) or "sender" not in msg or "message" not in msg:
                return "Error: Each message must have 'sender' and 'message' fields", ""
        
        # Summarize
        summarizer = Summarizer()
        result = summarizer.summarize(messages)
        
        # Format output
        summary = result["summary"]
        key_points = "\n".join([f"• {point}" for point in result["key_points"]])
        
        return summary, key_points
        
    except json.JSONDecodeError:
        return "Error: Invalid JSON format", ""
    except Exception as e:
        return f"Error: {str(e)}", ""


# Create Gradio interface
with gr.Blocks(title="Chat Summarizer") as demo:
    gr.Markdown("# 💬 Chat Summarization AI")
    gr.Markdown("Paste your chat messages as JSON and get a summary with key points.")
    
    with gr.Row():
        json_input = gr.Textbox(
            label="Chat Messages (JSON)",
            placeholder='[{"sender": "Alice", "message": "Hello!"}, {"sender": "Bob", "message": "Hi there!"}]',
            lines=10
        )
    
    submit_btn = gr.Button("Summarize", variant="primary")
    
    with gr.Row():
        summary_output = gr.Textbox(label="Summary", lines=3)
        key_points_output = gr.Textbox(label="Key Points", lines=6)
    
    submit_btn.click(
        fn=summarize_chat,
        inputs=json_input,
        outputs=[summary_output, key_points_output]
    )
    
    gr.Markdown("**Note:** Make sure OPENROUTER_API_KEY is set in your .env file")


if __name__ == "__main__":
    print("Starting Chat Summarization AI...")
    print("Loading environment variables...")
    import config
    print(f"API Key loaded: {bool(config.OPENROUTER_API_KEY)}")
    print(f"Model: {config.MODEL_ID}")
    print("Launching Gradio interface...")
    demo.launch()
