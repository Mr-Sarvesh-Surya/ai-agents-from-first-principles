from typing import Any
from shared.llm import LocalLLM
from shared.utils import extract_json_from_text
from shared.tools import get_tools_schema, execute_tool
from agent.state import AgentState
from agent.memory import Memory
from agent.planner import create_plan,create_atomic_action,create_aot_graph,execute_graph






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



        self.state=AgentState()

        self.memory=Memory()

    
    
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

        options ="\n".join(f"-{choice}"for choice in choices)  ##converts the list into readable test for the prompt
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
    
    
    

#---------------------------------------------------------
    ## Tool calling 
#-------------------------------------------------------
    def request_tool(self, user_input:str)->dict|None:
        """
        Have the model request a tool call
        args :
            user_input:The users request
        Returns :
             tool call specification of None it request failed 
        """

        prompt = f"""{self.system_prompt}

You are a tool-calling assistant. When asked a math question, you must respond with ONLY valid JSON.

Available tool: calculator
- Parameters: a (number), b (number), operation ("add", "subtract", "multiply", or "divide")

CRITICAL INSTRUCTIONS:
1. Respond with ONLY valid JSON
2. No explanations, no markdown, no other text
3. Start your response with {{ and end with }}

Example format:
{{"tool": "calculator", "arguments": {{"a": 42, "b": 7, "operation": "multiply"}}}}

User request: {user_input}

Response (JSON only):"""
        for attempt in range(3):
            response = self.llm.generate(prompt, temperature=0.0)
            parsed=extract_json_from_text(response)


            if parsed and "tool" in parsed and "arguments" in parsed:
                return parsed

        
            return None
    

    def execute_tool_call(self,tool_call:dict)->Any:
        return execute_tool(tool_call["tool"],tool_call["arguments"])
    


    #------------------------------------------------------------
    # Agent loop 
    #-----------------------------------------------------------

    def agent_step(self,user_input:str)->dict|None:
        """
        Execute one step of the agent loop : observe -> decide -> act 
        returns : action decision or None if step failed 
        """
        state_dict=self.state.to_dict()
        prompt = f"""{self.system_prompt}

You are an agent. You must decide the next action and respond with ONLY valid JSON.

Current state: steps={state_dict.get('steps', 0)}, done={state_dict.get('done', False)}

Available actions: analyze, research, summarize, answer, done

CRITICAL INSTRUCTIONS:
1. Respond with ONLY valid JSON
2. No explanations, no markdown, no other text
3. Start your response with {{ and end with }}

Required JSON format:
{{"action": "action_name", "reason": "explanation"}}

User input: {user_input}

Response (JSON only):"""
        
        for attempt in range(3):
            response=self.llm.generate(prompt,temperature=0.0)
            parsed=extract_json_from_text(response)

            if parsed and "action" in parsed:
                if "reason" not in parsed:
                    parsed["reason"] =f"Taking action:{parsed['action']}"
                self.state.increment_steps()
                return parsed
            
        return None
    

    def run_loop(self,user_input:str,max_steps:int=5):
        """
        Run the agent loop for multiple steps
        args :
        user_input : initial user input 
        max_steps : Maximum number of steps to execute 

        Returns : 
            list of action results 
        """
        self.state.reset()
        results=[]

        while not self.state.done and self.state.steps<max_steps:
            action=self.agent_step(user_input)

            if action : 
                results.append(action)

                #simple termination condition 
                if action.get("action")=="done":
                    self.state.mark_done()
            else:
                break
        return results
    
##-----------------------------------------------------------------------
    ## Memory 
    def run_with_memory(self,user_input:str)->dict | None:
        """
        Run agent with memory context 
        """
        memory_context= self.memory.get_all()
        # Build memory context string
        if memory_context:
            memory_str = "You remember the following:\n" + "\n".join(f"- {item}" for item in memory_context)
        else:
            memory_str = "You have no memories yet."
        
        prompt = f"""{self.system_prompt}

You are an agent with memory. You must respond with ONLY valid JSON.

{memory_str}

CRITICAL INSTRUCTIONS:
1. Respond with ONLY valid JSON
2. No explanations, no markdown, no other text
3. Start your response with {{ and end with }}
4. If the user tells you information (like their name), save it to memory
5. If the user asks about something you remember, USE YOUR MEMORY to answer

Required JSON format:
{{"reply": "your response text", "save_to_memory": "fact to remember" or null}}

Examples:
- User says "My name is Alice" → {{"reply": "Nice to meet you, Alice!", "save_to_memory": "User's name is Alice"}}
- User asks "What's my name?" and you remember "User's name is Alice" → {{"reply": "Your name is Alice", "save_to_memory": null}}

User input: {user_input}

Response (JSON only):"""
        
        for attempt in range(3):
            response = self.llm.generate(prompt, temperature=0.0)
            parsed = extract_json_from_text(response)
            
            if parsed and "reply" in parsed:
                # Save to memory if requested
                if parsed.get("save_to_memory"):
                    self.memory.add(parsed["save_to_memory"])
                
                self.state.increment_step()
                return parsed
        
        return None
    


    ## Planning 
    def create_plan(self, goal: str) -> dict | None:
        """
        Generate a plan to achieve a goal.
        
        Lesson 08 version.
        
        Args:
            goal: The goal to achieve
            
        Returns:
            Plan with steps
        """
        plan = create_plan(self.llm, goal)
        
        if plan:
            self.state.current_plan = plan
        
        return plan
    

    
    def execute_plan(self, plan: dict) -> list:
        """
        Execute a plan step by step.
        
        Args:
            plan: Plan dictionary with "steps" list
            
        Returns:
            List of execution results
        """
        if not plan or "steps" not in plan:
            return []
        
        results = []
        
        for step in plan["steps"]:
            # Simple execution - in reality you'd call tools, etc.
            result = {
                "step": step,
                "executed": True
            }
            results.append(result)
            self.state.increment_step()
        
        return results
    


    ## Atomic Actions 

    def create_atomic_action(self, step:str)->dict|None:
        """
        Convert a plan step into an atomic system 
        

        Atomic actions are the smallest possible actions that can be :
        - Validated independently
        - Tested in isolation 
        - Executed safely
        -Rolled back if needed 

        args : 
            step : A step from a aplan 

        Returns : 
             Atomic action dictionary with "action" and " inputs " or None if generation failed 
        """

        return create_atomic_action(self.llm, step)
    

    ### Atom of Thought (AOT)

    def create_aot_plan(self,goal:str)->dict|None:
        """
        Generate an AoT execution graph

        returns :  AoT graph with atomic nodes dependencies  
        """

        return create_aot_graph(self.llm, goal)
    

    def execute_aot_plan(self,graph:dict)->list:
        """
        Execute an AoT graph respecting dependencies 

        Returns :
            List of execution results 
        """

        def execute_action(action:str):
            return f"Executed: {action}"
        
        return execute_graph(graph,execute_action)
    




    



    









            

            
    
      
        

