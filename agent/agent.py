from typing import Any
from shared.llm import LocalLLM
from shared.utils import extract_json_from_text


class Agent:
    def __init__(self):
        """Initalize the agent"""
        self.llm= LocalLLM()

        self.system_prompt=(
            "You are a calm, precise, and helpful AI assistant. "
            "You explain concepts simply and avoid unnecessary jargon. "
            "You are honest about what you know and don't know."
        )

        self.schema="""{
        "topic":string,
        "difficulty":"beginner" | "Intermediate" | "advanced"}
"""



        #self.state=AgentState()

        #self.memory=Memory()

    
    
    def simple_generate(self,user_input:str)->str:
        return self.llm.generate(user_input)

    
    ## System prompts 
    def generate_with_role(self,user_input:str)->str:
        """
        Generate with a system prompt to shape behavior 
        """
        prompt= f"""(self.system_prompt)
User : {user_input}
Assistant:"""
        response = self.llm.generate(prompt)
        #clean up any potential tag artifacts 
        response = response.replace('<SYSTEM>','').replace('</SYSTEM>','')
        response = response.replace('<USER>','').replace('</USER>','')
        return response.strip()
    

    ## generating structured output 
    def generate_structured(self,user_input:str, schema:str)->dict |None:
        """
        schema :JSON schema description
        user_input: The users question or request

        returns :
         parsed JSON dictionary or None if all retries failed 
        """
        prompt= f"""{self.system_prompt}

CRITICAL INSTRUCTIONS:
1. Respond with ONLY valid JSON
2. No explanations , no markdown, no extra text before or after the JSON
3. Start your response with {{and end with}}

Schema you must follow
{self.schema}
User request : {user_input}
Response (JSON only):"""
        
        #try up to 3 times 
        for attempt in range(3):
            response = self.llm.generate(prompt,temperature=0.0)
            parsed=extract_json_from_text(response)

            if parsed is not None:
                return parsed
            
        return None
    



    ## Decision making 
    def decide(self,user_input:str, choices:list[str])->str| None:
        """
        make the model choose from a finit set of options 
        
        """

        options ="\n".join(f"-{choice}"for choice in choices)
        prompt=f"""{self.system_prompt}
Your must choose one of the following options . Respond with ONLY valid JSON.

CRITICAL INSTRUCTIONS:
1. Respond with ONLY valid JSON
2. No explanations , no markdown , no other text
3. Start your responses with {{and end with}}

Available choices :
{options}

Required JSON format:
{{"decision : "one_of_the_choices_above"}}

User requests :{user_input}

Responses (JSON only):"""
        for attempt in range(3):
            response =self.llm.generate(prompt, temperature=0.0)
            parsed=extract_json_from_text(response)

            if parsed and "decision" in parsed:
                decision=parsed["decision"]
                if decision in choices:
                    return decision
                

        return None
    
      
        

