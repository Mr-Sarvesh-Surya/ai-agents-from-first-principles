"""
Agent state management 
State is explicit , inspectable , and modifiable . 
It's not hidden in conversation history or mysterious context .
"""

class AgentState : 
    """
    Represents the current state of the agent 
    This grows throughout the lessons  as we add capablities 
    """

    def __init__(self):
        """Initalize a new agent state ."""
        self.steps=0
        self.done=False
        self.current_plan=None
        self.last_action=None

    
    def increment_step(self):
        """Increment the step counter"""
        self.steps+=1

    def mark_done(self):
        """Mark the agents task as complete"""
        self.done=True

    def reset(self):
        """Reset the state for a new task."""
        self.steps=0
        self.done=False
        self.current_plan=None
        self.last_action=None

    def to_dict(self)->dict:
        """
        convert state to a dictionar for a serialization or prompts
        returns:
            dictionary representation of the state 
        """
        return{
            "steps":self.steps,
            "done":self.done,
            "current_plan":self.current_plan,
            "last_action":self.last_action,
        }
    
    def __repr__(self)->str:
        """string reprsentaion of the state """
        return f"AgentState(step={self.steps},done={self.done})"