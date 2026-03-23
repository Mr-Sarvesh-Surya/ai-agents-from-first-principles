from typing import Any
from shared.llm import LocalLLM

class Agent:
    def __init__(self):
        """Initalize the agent"""
        self.llm= LocalLLM()

        self.system_prompt=(
            "You are a calm, precise, and helpful AI assistant. "
            "You explain concepts simply and avoid unnecessary jargon. "
            "You are honest about what you know and don't know."
        )
    

    def simple_generate(self,user_input:str)->str:
        return self.llm.generate(user_input)
