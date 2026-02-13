#print("DEBUG: main.py loaded")
from config.settings import (
    OLLAMA_BASE_URL,
    MODEL_NAME,
    SYSTEM_PROMPT
)
from controller.chat_controller import ChatController
from memory.conversation_memory import ConversationMemory
from prompt.prompt_builder import PromptBuilder
from llm.ollama_client import OllamaClient


def main():
    memory = ConversationMemory(SYSTEM_PROMPT)
    prompt_builder = PromptBuilder()
    llm_client = OllamaClient(
        base_url=OLLAMA_BASE_URL,
        model=MODEL_NAME
    )

    controller = ChatController(
        memory=memory,
        prompt_builder=prompt_builder,
        llm_client=llm_client
    )

    print("🤖 Local AI Chatbot (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in {"exit", "quit"}:
            break

        response = controller.handle_user_input(user_input)
        print(f"\nAssistant: {response}\n")


if __name__ == "__main__":
    main()