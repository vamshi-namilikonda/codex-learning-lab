"""A small command-line chat app using LangChain and OpenAI."""

import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI


SYSTEM_PROMPT = "You are a helpful, clear, and friendly assistant."


def main() -> None:
    """Start a chat session in the terminal."""
    load_dotenv()

    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit(
            "OPENAI_API_KEY is missing. Copy .env.example to .env and add an "
            "OpenAI Platform API key. A ChatGPT sign-in is not an API key."
        )

    model_name = os.getenv("OPENAI_MODEL", "gpt-5-nano")
    model = ChatOpenAI(model=model_name)
    messages = [SystemMessage(content=SYSTEM_PROMPT)]

    print(
        f"LangChain chat is ready ({model_name}). "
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
            print(f"Request failed: {error}\n")
            continue

        messages.append(response)
        print(f"Assistant: {response.text}\n")


if __name__ == "__main__":
    main()
