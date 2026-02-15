from ai_dev_agent.agent.core.llm_client import LLMClient
from ai_dev_agent.agent.core.prompt_manager import PromptManager
from ai_dev_agent.agent.core.action_parser import ActionParser
from ai_dev_agent.agent.core.command_router import CommandRouter


class AIDevAgent:
    def __init__(self, unsafe: bool = False):
        self.llm = LLMClient()
        self.prompt = PromptManager()
        self.parser = ActionParser()
        self.router = CommandRouter(unsafe=unsafe)

    def process(self, user_input: str) -> str:
        messages = self.prompt.build(user_input)
        llm_response = self.llm.ask(messages)
        self.prompt.add_assistant_message(llm_response)
        action = self.parser.parse(llm_response)
        result = self.router.route(action)
        return result
