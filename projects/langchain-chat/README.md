# LangChain Chat

A small terminal chat app built with LangChain's `ChatOpenAI` integration. It
keeps the messages from the current run in memory, so replies can use the earlier
turns. `/reset` clears that history and `/quit` exits.

## Important: API key

This app needs an **OpenAI Platform API key** in `OPENAI_API_KEY`. A ChatGPT
login or subscription does not provide API authentication for this app. API
usage is billed separately from ChatGPT; check your Platform billing and model
access before sending requests.

Create a key in the [OpenAI Platform API keys page](https://platform.openai.com/api-keys).
Keep it in your local `.env` file. Do not commit or share that file.

## Set up on Windows

From this folder in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
```

Replace the placeholder value of `OPENAI_API_KEY` in `.env` with your key.
Then start the app:

```powershell
python chat_app.py
```

Type `/reset` to clear conversation history or `/quit` to exit. Conversation
history is held only in memory and is discarded when the program exits.

## Files

- `chat_app.py`: command-line conversation loop and LangChain model setup.
- `requirements.txt`: Python packages used by the app.
- `.env.example`: safe template; the real `.env` file is ignored by Git.
