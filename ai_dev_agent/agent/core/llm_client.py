import requests
from ai_dev_agent.agent.utils.config_loader import ConfigLoader
from ai_dev_agent.agent.utils.logger import get_logger


class LLMClient:
    """
    Client per interagire con Ollama in locale.
    """

    def __init__(self):
        self.config = ConfigLoader().load()
        self.logger = get_logger(__name__)

        llm_cfg = self.config.get("llm", {})

        self.model = llm_cfg.get("model", "llama3")
        self.host = llm_cfg.get("host", "http://localhost:11434")
        self.endpoint = llm_cfg.get("endpoint", "/api/generate")

        self.url = f"{self.host}{self.endpoint}"

    def ask(self, messages: list[dict]) -> str:
        """
        Invia un prompt a Ollama e restituisce la risposta come stringa.
        """
        prompt = self._format_messages(messages)

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        #self.logger.info(f"Invio richiesta a Ollama: modello={self.model}")

        try:
            response = requests.post(self.url, json=payload)
            response.raise_for_status()
        except Exception as e:
            self.logger.error(f"Errore nella richiesta a Ollama: {e}")
            return '{"action": "message", "content": "Errore nella comunicazione con Ollama."}'

        data = response.json()
        return data.get("response", "")

    def _format_messages(self, messages: list[dict]) -> str:
        """
        Ollama non supporta chat multiruolo nativa.
        Quindi convertiamo tutto in un prompt testuale.
        """
        formatted = ""

        for msg in messages:
            role = msg["role"].upper()
            content = msg["content"]
            formatted += f"{role}: {content}\n"

        return formatted
