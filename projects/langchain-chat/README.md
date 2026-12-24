# LangChain Chat with Ollama

A small terminal chat app built with LangChain's `ChatOllama` integration. It
keeps messages from the current run in memory, so replies can use earlier
turns. `/reset` clears that history and `/quit` exits.

The model runs locally through Ollama. No OpenAI API key is needed. The first
model download requires internet and about 2 GB of disk space; after that, chat
requests are sent to the local Ollama service at `http://localhost:11434`.

## 1. Install Ollama and download a model

Install Ollama for Windows from [ollama.com/download/windows](https://ollama.com/download/windows), then open Ollama. In a new PowerShell window, download the starter model:

```powershell
ollama pull llama3.2:3b
ollama list
```

The model name in the app must match a model shown by `ollama list`.

## 2. Install Python dependencies

From this project folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

The `.env` file lets you change the model or Ollama address. You can leave the
default values as they are.

## 3. Start the chat app

```powershell
python chat_app.py
```

Type `/reset` to clear conversation history or `/quit` to exit. History is
held only in memory and is discarded when the program exits.

## Files

- `chat_app.py`: terminal conversation loop and LangChain model setup.
- `requirements.txt`: Python packages used by the app.
- `.env.example`: optional local settings template; `.env` is ignored by Git.
