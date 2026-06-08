"""
Base agent class for the multi-agent system.
"""
import json
from typing import Any, Dict, List, Optional
from anthropic import Anthropic
from config.settings import settings
from tools.base_tools import TOOLS_REGISTRY, execute_tool


class BaseAgent:
    """Base class for all agents in the system."""
    
    def __init__(
        self,
        name: str,
        role: str,
        system_prompt: Optional[str] = None,
        tools: Optional[List[str]] = None,
        max_iterations: int = 10
    ):
        """
        Initialize an agent.
        
        Args:
            name: Name of the agent
            role: Role/description of the agent
            system_prompt: System prompt for the agent
            tools: List of tool names the agent can use
            max_iterations: Maximum number of iterations for tool use
        """
        self.name = name
        self.role = role
        self.system_prompt = system_prompt or f"You are {name}, a helpful AI assistant. Your role is: {role}"
        self.tools = tools or []
        self.max_iterations = max_iterations
        
        self.client = Anthropic(api_key=settings.anthropic_api_key)
        self.conversation_history = []
        self.model = settings.model
        self.max_tokens = settings.max_tokens
        self.temperature = settings.temperature
    
    def get_available_tools(self) -> List[Dict[str, Any]]:
        """Get tool definitions for available tools."""
        available_tools = []
        for tool_name in self.tools:
            if tool_name in TOOLS_REGISTRY:
                tool_def = TOOLS_REGISTRY[tool_name]
                available_tools.append({
                    "name": tool_def.name,
                    "description": tool_def.description,
                    "input_schema": tool_def.input_schema
                })
        return available_tools
    
    def process_tool_call(self, tool_name: str, tool_input: Dict[str, Any]) -> str:
        """Process a tool call and return the result."""
        print(f"[{self.name}] Using tool: {tool_name}")
        result = execute_tool(tool_name, tool_input)
        print(f"[{self.name}] Tool result: {result}")
        return result
    
    def chat(self, user_message: str) -> str:
        """
        Send a message to the agent and get a response.
        
        Args:
            user_message: The user's message
        
        Returns:
            The agent's response
        """
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        # Get tools for this agent
        tools = self.get_available_tools()
        
        # Agentic loop
        for iteration in range(self.max_iterations):
            # Create message with Claude
            response = self.client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                system=self.system_prompt,
                tools=tools if tools else None,
                messages=self.conversation_history
            )
            
            # Check if we need to process tool calls
            if response.stop_reason == "tool_use":
                # Process all tool calls in the response
                assistant_message = {"role": "assistant", "content": response.content}
                self.conversation_history.append(assistant_message)
                
                tool_results = []
                for content_block in response.content:
                    if content_block.type == "tool_use":
                        tool_result = self.process_tool_call(
                            content_block.name,
                            content_block.input
                        )
                        tool_results.append({
                            "type": "tool_result",
                            "tool_use_id": content_block.id,
                            "content": tool_result
                        })
                
                # Add tool results to history
                self.conversation_history.append({
                    "role": "user",
                    "content": tool_results
                })
            
            else:
                # Model finished (end_turn or stop)
                for content_block in response.content:
                    if hasattr(content_block, "text"):
                        final_response = content_block.text
                        self.conversation_history.append({
                            "role": "assistant",
                            "content": final_response
                        })
                        return final_response
                break
        
        return "Agent reached maximum iterations without providing a final response."
    
    def reset_conversation(self) -> None:
        """Reset the conversation history."""
        self.conversation_history = []
    
    def get_conversation_history(self) -> List[Dict[str, Any]]:
        """Get the conversation history."""
        return self.conversation_history
