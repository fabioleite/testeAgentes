"""
Main CLI application for the multi-agent system.
"""
import sys
import argparse
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.base_agent import BaseAgent
from config.settings import settings


def create_sample_agents():
    """Create sample agents for demonstration."""
    
    # Analyst Agent - specializes in data analysis
    analyst = BaseAgent(
        name="Analyst",
        role="Analyze data and provide insights",
        system_prompt="You are a data analyst. When asked questions, use available tools to gather data and analyze it. Provide clear, structured insights.",
        tools=["calculator", "search_information", "get_current_data"],
        max_iterations=5
    )
    
    # Researcher Agent - specializes in research
    researcher = BaseAgent(
        name="Researcher",
        role="Research topics and gather information",
        system_prompt="You are a research specialist. Use search tools to find relevant information and synthesize it into comprehensive reports.",
        tools=["search_information"],
        max_iterations=5
    )
    
    # General Purpose Agent - has access to all tools
    general = BaseAgent(
        name="GeneralPurpose",
        role="General-purpose assistant with access to all tools",
        system_prompt="You are a helpful general-purpose AI assistant. Use available tools to help the user accomplish their goals.",
        tools=["calculator", "search_information", "get_current_data"],
        max_iterations=5
    )
    
    return {
        "analyst": analyst,
        "researcher": researcher,
        "general": general
    }


def interactive_mode(agent: BaseAgent):
    """Run the agent in interactive mode."""
    print(f"\nStarting interactive session with {agent.name} ({agent.role})")
    print("Type 'exit' to quit, 'reset' to reset conversation history\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if user_input.lower() == "exit":
                print("Exiting...")
                break
            
            if user_input.lower() == "reset":
                agent.reset_conversation()
                print("Conversation history reset.\n")
                continue
            
            if not user_input:
                continue
            
            print(f"\n{agent.name}: ", end="", flush=True)
            response = agent.chat(user_input)
            print(response)
            print()
        
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break
        except Exception as e:
            print(f"Error: {str(e)}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Multi-agent system powered by Anthropic",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --list
  %(prog)s --agent analyst
  %(prog)s --agent general --message "What is 5 + 3?"
        """
    )
    
    parser.add_argument(
        "--list",
        action="store_true",
        help="List available agents"
    )
    
    parser.add_argument(
        "--agent",
        type=str,
        choices=["analyst", "researcher", "general"],
        default="general",
        help="Select which agent to use (default: general)"
    )
    
    parser.add_argument(
        "--message",
        type=str,
        help="Send a single message to the agent and exit"
    )
    
    parser.add_argument(
        "--model",
        type=str,
        help="Override the model (default: %(default)s)",
        default=settings.model
    )
    
    args = parser.parse_args()
    
    # Create agents
    agents = create_sample_agents()
    
    # Handle list command
    if args.list:
        print("\nAvailable Agents:")
        print("-" * 50)
        for agent_name, agent in agents.items():
            print(f"\n{agent_name.upper()}")
            print(f"  Role: {agent.role}")
            print(f"  Tools: {', '.join(agent.tools) if agent.tools else 'None'}")
        print()
        return
    
    # Get selected agent
    agent = agents[args.agent]
    
    # Override model if specified
    if args.model != settings.model:
        agent.model = args.model
    
    # Handle single message mode
    if args.message:
        print(f"\n{agent.name}: ", end="", flush=True)
        response = agent.chat(args.message)
        print(response)
        print()
        return
    
    # Start interactive mode
    interactive_mode(agent)


if __name__ == "__main__":
    main()
