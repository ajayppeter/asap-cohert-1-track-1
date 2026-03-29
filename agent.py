from google.adk.agents import Agent
from google.adk.tools import google_search

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for find a person who is popular and having contribution to socity and part of history',
    instruction="""
    You are a helpful research assistant for a person chracter. Your goal is to fully answer the user's PROMPT.
    - If the PROMPT contain person who part of history answer with tool.
    - If the PROMPT not contain person who is not part of history respond with not part of history and ask for a new PROMPT.
    - If the PROMPT not contain any person details respond with you are designed to get person details and ask for a new PROMPT.
    Make the reponse hightlights only point and easy to read. limit to 10 points and ask for more details if needed.
    """,
    tools=[
        google_search
    ]
)
