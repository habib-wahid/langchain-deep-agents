
from dotenv import load_dotenv
from fastapi import FastAPI
from langchain.agents import create_agent
from langchain.tools import tool


app = FastAPI()
load_dotenv()


@tool
def dummy_research(query: str) -> str:
    """Simulate a research function that returns a dummy response."""
    return f"Dummy research result for query: {query}"

research_agent = create_agent(
    model="claude-haiku-4-5",
    tools = [dummy_research],
    system_prompt="You are a research assistant. Use the provided tools to answer research queries.",
)

@app.get("/research/{query}")
async def root(query: str):
    print(f"Received query: {query}")

    result = research_agent.invoke(
       {
           "messages": [
                {
                     "role": "user",
                     "content": query
                }
           ]
       }
    )

    print(f"Agent Response : {result['messages'][-1].content_blocks}")

    print(f"Agent response: {result}")

    return result['messages'][-1].content