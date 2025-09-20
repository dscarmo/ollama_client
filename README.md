# Ollama Chat Demo

A simple Gradio-based chat interface for interacting with local Ollama models.

## Features

- 🤖 Chat with local Ollama models
- 🎨 Clean, modern Gradio interface
- 🔄 Dynamic model selection (automatically detects available models)
- 🔄 Refresh models button to update the list
- 💬 Chat history
- 🧹 Clear chat functionality
- 📱 Responsive design

## Prerequisites

1. **Ollama installed and running**: Make sure you have Ollama installed and at least one model pulled
2. **Python 3.13+**: As specified in pyproject.toml

## Setup

1. **Install dependencies**:
   ```bash
   pip install -e .
   ```

2. **Start Ollama server** (in a separate terminal):
   ```bash
   ollama serve
   ```

3. **Pull a model** (if you haven't already):
   ```bash
   ollama pull llama3.2
   # or any other model like:
   # ollama pull llama3.1
   # ollama pull codellama
   # ollama pull mistral
   ```

## Usage

Run the chat demo:

```bash
python main.py
```

Or directly:

```bash
python ollama_client.py
```

The interface will open at `http://127.0.0.1:7860`

## Available Models

The demo automatically detects all models you have pulled with Ollama. The model dropdown will show all available models, and you can refresh the list using the "🔄 Refresh Models" button if you pull new models while the app is running.

Common models you might want to try:
- `llama3.2` - Latest Llama model
- `llama3.1` - Previous Llama version
- `codellama` - Code-focused model
- `mistral` - Efficient model
- `gemma` - Google's model
- `gemma3:4b` - Smaller Gemma variant

To pull a model: `ollama pull <model_name>`

## Troubleshooting

- **Connection Error**: Make sure Ollama server is running (`ollama serve`)
- **Model Not Found**: Pull the model first (`ollama pull <model_name>`)
- **Port Already in Use**: Change the port in the code if 7860 is occupied

## Example Prompts

Try these example prompts to test the interface:

- "Hello! How are you?"
- "Explain quantum computing in simple terms"
- "Write a Python function to calculate fibonacci numbers"
- "What are the benefits of renewable energy?"
