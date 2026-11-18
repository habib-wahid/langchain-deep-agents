from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()

def get_weather_info(city: str) -> str:
    """Get the current weather for a given city."""
    # Placeholder function to simulate fetching weather information
    # In a real implementation, you would call a weather API here
    return f"The current weather in {city} is sunny with a temperature of 25°C."

def main():
    print("Hello from agent-harness!")

    agent = create_agent(
        model="claude-sonnet-4-6",
        tools=[get_weather_info],
        system_prompt="You are a helpful assistant that provides weather information.",
    )

    result = agent.invoke(
        {"messages": [{"role": "user", "content": "What is the weather in Dhaka?"}]}
    )

    print("Agent response:", result["messages"][-1].content)


if __name__ == "__main__":
    main()
