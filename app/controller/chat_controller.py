class ChatController:
    def __init__(self, memory, prompt_builder, llm_client):
        self.memory = memory
        self.prompt_builder = prompt_builder
        self.llm_client = llm_client

    def handle_user_input(self, user_input: str) -> str:
        # 1. Store user input
        self.memory.add_user_message(user_input)

        # 2. Build prompt
        messages = self.prompt_builder.build(
            self.memory.get_messages()
        )

        # 3. Call LLM
        response = self.llm_client.generate(messages)

        # 4. Store assistant response
        self.memory.add_assistant_message(response)

        return response