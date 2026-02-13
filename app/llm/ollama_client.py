import requests


class OllamaClient:
    def __init__(self, base_url: str, model: str):
        self.base_url = base_url
        self.model = model

    def generate(self, messages: list) -> str:
        url = f"{self.base_url}/api/chat"

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False
        }

        response = requests.post(url, json=payload)
        response.raise_for_status()

        data = response.json()
        return data["message"]["content"]