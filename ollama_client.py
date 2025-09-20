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


def chat_with_ollama_stream(message: str, history: List[dict], model_name: str = "gemma3:4b"):
    """
    Chat with Ollama model using streaming and yield response tokens
    
    Args:
        message: User's input message
        history: Chat history as list of message dictionaries
        model_name: Name of the Ollama model to use
    
    Yields:
        Tuple of (empty string, updated history with streaming response)
    """
    try:
        # Add user message to history
        history.append({"role": "user", "content": message})
        
        # Create clean history for Ollama (without empty assistant message)
        ollama_history = history.copy()
        
        # Debug: Print the clean history being sent to Ollama
        print(f"DEBUG - Clean history being sent to Ollama:")
        for i, msg in enumerate(ollama_history):
            print(f"  {i}: {msg}")
        print(f"DEBUG - Total messages in clean history: {len(ollama_history)}")
        
        # Initialize bot response
        bot_response = ""
        history.append({"role": "assistant", "content": ""})
        
        # Stream response from Ollama with clean conversation history
        stream = ollama.chat(
            model=model_name,
            messages=ollama_history,
            stream=True
        )
        
        # Yield each token as it comes
        for chunk in stream:
            if chunk['message']['content']:
                bot_response += chunk['message']['content']
                # Update the last message in history with current response
                history[-1] = {"role": "assistant", "content": bot_response}
                yield "", history
        
    except Exception as e:
        error_msg = f"Error: {str(e)}"
        history.append({"role": "assistant", "content": error_msg})
        yield "", history


def create_chat_interface():
    """
    Create and return the Gradio chat interface
    """
    with gr.Blocks(title="Ollama Chat Demo", theme=gr.themes.Soft()) as demo:
        gr.Markdown("# Ollama Chat Demo")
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
        refresh_btn = gr.Button("Refresh Models", variant="secondary", size="sm")
        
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
            lines=1,
            max_lines=1
        )
        
        # Submit button
        submit_btn = gr.Button("Send", variant="primary")
        
        # Clear button
        clear_btn = gr.Button("Clear Chat", variant="secondary")
        
        # Event handlers
        def submit_message(message, history, model):
            if not message.strip():
                return "", history
            # Return the generator directly - Gradio will handle the streaming
            for response in chat_with_ollama_stream(message, history, model):
                yield response
        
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
        gr.Markdown("### Try these example prompts:")
        gr.Markdown("- 'Hello! How are you?'")
        gr.Markdown("- 'Explain quantum computing in simple terms'")
        gr.Markdown("- 'Write a Python function to calculate fibonacci numbers'")
        gr.Markdown("- 'What are the benefits of renewable energy?'")
    
    return demo



