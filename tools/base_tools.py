"""
Base tools for agents to use.
These are example tools that can be called by agents using tool_use.
"""
import json
from typing import Any, Callable, Dict, List
from pydantic import BaseModel, Field


class ToolDefinition(BaseModel):
    """Definition of a tool that an agent can use."""
    name: str = Field(..., description="Name of the tool")
    description: str = Field(..., description="Description of what the tool does")
    input_schema: Dict[str, Any] = Field(..., description="JSON schema for tool inputs")


# Example tools

def calculator(operation: str, a: float, b: float) -> float:
    """
    Perform basic mathematical operations.
    
    Args:
        operation: One of 'add', 'subtract', 'multiply', 'divide'
        a: First number
        b: Second number
    
    Returns:
        Result of the operation
    """
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    else:
        raise ValueError(f"Unknown operation: {operation}")


def search_information(query: str) -> str:
    """
    Search for information (placeholder - implement with real search).
    
    Args:
        query: Search query string
    
    Returns:
        Search results
    """
    # This is a placeholder. In a real application, you might integrate
    # with a search API, database, or knowledge base
    return f"Search results for: {query}"


def get_current_data() -> str:
    """
    Get current data (placeholder - implement with real data source).
    
    Returns:
        Current data in JSON format
    """
    # This is a placeholder. In a real application, you might fetch
    # data from databases, APIs, or files
    return json.dumps({"status": "operational", "timestamp": "now"})


# Tool registry

TOOLS_REGISTRY: Dict[str, ToolDefinition] = {
    "calculator": ToolDefinition(
        name="calculator",
        description="Perform mathematical calculations (add, subtract, multiply, divide)",
        input_schema={
            "type": "object",
            "properties": {
                "operation": {
                    "type": "string",
                    "enum": ["add", "subtract", "multiply", "divide"],
                    "description": "Mathematical operation to perform"
                },
                "a": {
                    "type": "number",
                    "description": "First operand"
                },
                "b": {
                    "type": "number",
                    "description": "Second operand"
                }
            },
            "required": ["operation", "a", "b"]
        }
    ),
    "search_information": ToolDefinition(
        name="search_information",
        description="Search for information on a given topic",
        input_schema={
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query string"
                }
            },
            "required": ["query"]
        }
    ),
    "get_current_data": ToolDefinition(
        name="get_current_data",
        description="Get current system data and status",
        input_schema={
            "type": "object",
            "properties": {}
        }
    )
}


def execute_tool(tool_name: str, tool_input: Dict[str, Any]) -> str:
    """
    Execute a tool by name with the given input.
    
    Args:
        tool_name: Name of the tool to execute
        tool_input: Input parameters for the tool
    
    Returns:
        Result of tool execution as a string
    """
    if tool_name == "calculator":
        try:
            result = calculator(**tool_input)
            return str(result)
        except Exception as e:
            return f"Error: {str(e)}"
    
    elif tool_name == "search_information":
        try:
            result = search_information(**tool_input)
            return result
        except Exception as e:
            return f"Error: {str(e)}"
    
    elif tool_name == "get_current_data":
        try:
            result = get_current_data()
            return result
        except Exception as e:
            return f"Error: {str(e)}"
    
    else:
        return f"Unknown tool: {tool_name}"
