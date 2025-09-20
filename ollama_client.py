"""
Simple Gradio chat demo using local Ollama model server
"""

import gradio as gr
import ollama
from typing import List, Tuple


def get_available_models() -> List[str]:
    """
    Get list of available models from Ollama
    
    Returns:
        List of model names
    """
    try:
        models = ollama.list()
        # Models are returned as a list of Model objects with 'model' attribute
        return [model.model for model in models.models]
    except Exception as e:
        print(f"Error fetching models: {e}")
        return []


def chat_with_ollama(message: str, history: List[dict], model_name: str = "gemma3:4b") -> Tuple[str, List[dict]]:
    """
    Chat with Ollama model and return response with updated history
    
    Args:
        message: User's input message
        history: Chat history as list of message dictionaries
        model_name: Name of the Ollama model to use
    
    Returns:
        Tuple of (empty string, updated history)
    """
    try:
        # Add user message to history
        history.append({"role": "user", "content": message})
        
        # Get response from Ollama
        response = ollama.chat(
            model=model_name,
            messages=[
                {"role": "user", "content": message}
            ]
        )
        
        # Extract the response content
        bot_response = response['message']['content']
        
        # Add bot response to history
        history.append({"role": "assistant", "content": bot_response})
        
        return "", history
        
    except Exception as e:
        error_msg = f"Error: {str(e)}"
        history.append({"role": "assistant", "content": error_msg})
        return "", history


def create_chat_interface():
    """
    Create and return the Gradio chat interface
    """
    with gr.Blocks(title="Ollama Chat Demo", theme=gr.themes.Soft()) as demo:
        gr.Markdown("# 🤖 Ollama Chat Demo")
        gr.Markdown("Chat with your local Ollama model server!")
        
        # Get available models dynamically
        available_models = get_available_models()
        default_model = available_models[0] if available_models else None
        
        # Model selection dropdown
        model_dropdown = gr.Dropdown(
            choices=available_models,
            value=default_model,
            label="Select Model",
            info="Choose which Ollama model to use"
        )
        
        # Refresh models button
        refresh_btn = gr.Button("🔄 Refresh Models", variant="secondary", size="sm")
        
        # Chat interface
        chatbot = gr.Chatbot(
            height=500,
            label="Chat with Ollama",
            show_label=True,
            type="messages"
        )
        
        # Message input
        msg = gr.Textbox(
            placeholder="Type your message here...",
            label="Your Message",
            lines=2
        )
        
        # Submit button
        submit_btn = gr.Button("Send", variant="primary")
        
        # Clear button
        clear_btn = gr.Button("Clear Chat", variant="secondary")
        
        # Event handlers
        def submit_message(message, history, model):
            if not message.strip():
                return "", history
            return chat_with_ollama(message, history, model)
        
        def clear_chat():
            return []
        
        def refresh_models():
            """Refresh the list of available models"""
            new_models = get_available_models()
            return gr.Dropdown(choices=new_models, value=new_models[0] if new_models else None)
        
        # Connect the interface
        submit_btn.click(
            submit_message,
            inputs=[msg, chatbot, model_dropdown],
            outputs=[msg, chatbot]
        )
        
        msg.submit(
            submit_message,
            inputs=[msg, chatbot, model_dropdown],
            outputs=[msg, chatbot]
        )
        
        clear_btn.click(
            clear_chat,
            outputs=chatbot
        )
        
        refresh_btn.click(
            refresh_models,
            outputs=model_dropdown
        )
        
        # Add some example prompts
        gr.Markdown("### 💡 Try these example prompts:")
        gr.Markdown("- 'Hello! How are you?'")
        gr.Markdown("- 'Explain quantum computing in simple terms'")
        gr.Markdown("- 'Write a Python function to calculate fibonacci numbers'")
        gr.Markdown("- 'What are the benefits of renewable energy?'")
    
    return demo


if __name__ == "__main__":
    # Create and launch the interface
    demo = create_chat_interface()
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False,
        show_error=True
    )

