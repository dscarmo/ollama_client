"""
Main entry point for the Ollama client application
"""

from ollama_client import create_chat_interface


def main():
    """
    Launch the Gradio chat interface
    """
    print("🚀 Starting Ollama Chat Demo...")
    print("📝 Make sure Ollama is running locally (ollama serve)")
    print("🌐 The interface will open at http://127.0.0.1:7860")
    print("=" * 50)
    
    # Create and launch the interface
    demo = create_chat_interface()
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False,
        show_error=True
    )


if __name__ == "__main__":
    main()
