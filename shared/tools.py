"""
tools are apis not abilites 
the agent requests tools , the system executes them.
"""

from typing import Any

def calculator (a:float , b:float, operation :str="add")->float:
    """
    simple calculator tool

    """
    operations={
        "add":lambda x,y : x+y,
        "subtract":lambda x,y : x-y,
        "multiply":lambda x,y : x*y,
        "divide": lambda x,y:x/y if y!=0 else float('inf')
    }

    if operation not in operations:
        raise ValueError(f"Unknown operation:{operation}")
    return operations[operation](a,b)


def get_tools_schema()->dict:
    """get the schema for available tools 
    this is what the agent sees when decidiing which tool to call

    returns : dictionary of tools names to their schemas 
    """
    return{
        "calculator":{
            "description":"perform basic arithematic operation",
            "parameters":{
                "a":{"type":"number","description":"First number"},
                "b":{"type":"number","description":"second number"},
                "Operation":{
                    "type":"string",
                    "enum":["add", "subtract","multiply","divide"],
                    "description":"The operation to perform"
                }
            },
            "required":["a","b"]
        }
    }


def execute_tool (tool_name:str,arguments:dict)->Any:
    """
    Execute a tool by name with given arguments 
    args :
         tool_name : Name of the tool to execute
         arguments : Dicitonary of arguments for the tool

    Returns : 
        result of the tool execution

    Raises : 
        ValueError : if tool doesn't exist 
    """

    tools={
        "calculator":calculator,

    }

    if tool_name not in tools:
        raise ValueError(f"Unknown tool:{tool_name}")
    return tools[tool_name](**arguments)