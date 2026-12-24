"""A small command-line chat app using LangChain and local Ollama."""

import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_ollama import ChatOllama


SYSTEM_PROMPT = "You are a helpful, clear, and friendly assistant."


def main() -> None:
    """Start a chat session in the terminal."""
    load_dotenv()

    model_name = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
    ollama_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    model = ChatOllama(model=model_name, base_url=ollama_url)
    messages = [SystemMessage(content=SYSTEM_PROMPT)]

    print(
        f"Local LangChain chat is ready ({model_name}). "
        "Type /quit to exit or /reset to clear history.\n"
    )

    while True:
        try:
            user_text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_text:
            continue
        if user_text.lower() in {"/quit", "/exit"}:
            print("Goodbye!")
            break
        if user_text.lower() == "/reset":
            messages = [SystemMessage(content=SYSTEM_PROMPT)]
            print("Conversation history cleared.\n")
            continue

        messages.append(HumanMessage(content=user_text))
        try:
            response = model.invoke(messages)
        except Exception as error:
            messages.pop()  # Keep history valid so the user can retry.
            print(
                f"Could not reach Ollama or load {model_name}. Make sure "
                "Ollama is running and the model is downloaded. "
                f"Details: {error}\n"
            )
            continue

        messages.append(response)
        print(f"Assistant: {response.text}\n")


if __name__ == "__main__":
    main()
