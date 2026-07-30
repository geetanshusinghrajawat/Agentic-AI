from langchain_openai import ChatOpenAI
from langchain_community.tools import tool
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
load_dotenv()

llm=ChatOpenAI(model='gpt-4o')

@tool
def add(a:int,b:int)->int:
    """ADDS TWO NUMBERS"""
    return a+b

def sub(a:int,b:int)->int:
    """SUBTRACT TWO NUMBERS"""
    return a-b


llm_with_tool=llm.bind_tools([add,sub])
response=llm_with_tool([HumanMessage(content='Add 4 and 9')])
print(response)
