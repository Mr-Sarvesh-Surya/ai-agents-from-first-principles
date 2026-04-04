"""
Agent memory system.
Memory is explicit storage , not consciouness.
It's data that persists across agent steps and can be queried 
"""

class Memory:
    """
    Simple memory storage for the agent 

    """

    def __init__(self):
        """Initalize empty memory"""
        self.items=[]

    def add(self,item:str):
        """
        Add an item to memory
        """
        if item and item not in self.items:
            self.items.append(item)
    
    def get_all(self)->list[str]:
        """
        Retrieve all memory iteams 
        returns:
            list of all stored items
        """
        return self.items.copy()
    
    def get_recent(self,n:int=5)->list[str]:
        """
        get the n most recent memory items 
        n: number of recent items to retrieve 
        """
        return self.items[-n:] if self.items else[]  #-n means start from the nth position from the end.
    
    def search(self,query:str)->list[str]:
        """
        simple search through memory items 
        """
        query_lower=query.lower()
        return[item for item in self.items if query_lower in item.lower()]
    
    def clear(self):
        """clear all memory"""
        self.items=[]

    def __len__(self)->int:
        return len(self.items)
    
    def __repr__(self)->str:
        """string representation of memory"""
        return f"Memory({len(self.items)} items)"

    
