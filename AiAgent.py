from langchain_classic import hub
from langsmith import Client
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_classic.agents import create_react_agent,AgentExecutor
import requests
from dotenv import load_dotenv
load_dotenv()

model=ChatGroq(model='llama-3.1-8b-instant')
client = Client()
prompt=client.pull_prompt('hwchase17/react',dangerously_pull_public_prompt=True)
#prompt=hub.pull('hwchase17/react', dangerously_pull_public_prompt=True)

search_tool=DuckDuckGoSearchRun()


agent=create_react_agent(llm=model,tools=[search_tool],prompt=prompt)

agent_executor=AgentExecutor(agent=agent,tools=[search_tool],verbose=True,handle_parsing_errors=True)

response=agent_executor.invoke({'input':'3 ways to visit Goa from Pune'})
print(response['output'])

