from google.adk.agents.llm_agent import Agent
from google.adk.models import LiteLlm
from google.adk.tools import google_search


root_agent = Agent(
    model=LiteLlm(model="gemini-2.0-flash"),
    name='root_agent',
    description='A helpful assistant for user questions. Use tool when needed',
    instruction='Answer user questions to the best of your knowledge',
    tools=[google_search]
)
