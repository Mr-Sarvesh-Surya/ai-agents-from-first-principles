import os
from dotenv import load_dotenv
from groq import Groq

class LocalLLM :

    def __init__(
            self,
            model_path : str = None,
            temperature : float=0.2,
            max_tokens: int =512, #the max no of tokens the model is allowed to generate 
            n_ctx: int=2048 #context window
    ):
        """Initalize Groq client"""
        self.client=Groq(api_key=os.getenv("GROQ_API_KEY"))
        self.model="llama-3.3-70b-versatile"
        self.temperature=temperature
        self.max_tokens=max_tokens

    def generate(self,prompt:str, temperature:float=None,stop:list[str]=None)->str:
        """
        Generat text from a prompt 
        args :
        prompt : full prompt string (system + user combined)
        temperature : optional override over default
        stop : optional stop sequences (passed to Groq API)
        returns :
        Generated text as plain string 
        """
        response =self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role":"user", "content":prompt}
            ], ## a list of dictionaries , each representing a message in the coversation each dictionariy must have a role and content 
            temperature=temperature if temperature is not None else self.temperature,
            max_tokens=self.max_tokens,
            stop=stop if stop is not None  else None,   
        )
        return response.choices[0].message.content.strip()