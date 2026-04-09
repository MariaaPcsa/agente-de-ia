from google.adk.agents.llm_agent import Agent
from google.adk.tools.google_search_tool import google_search

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='Assistente inteligente',
    instruction='Responda perguntas do usuário',
    tools=[google_search]
)