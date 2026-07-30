from langchain_openai import ChatOpenAI
from langchain_community.tools import tool
from langchain_core.messages import HumanMessage,AIMessage,ToolMessage
from dotenv import load_dotenv
load_dotenv()

llm=ChatOpenAI(model='gpt-4o')

# CREATING A TOOL

@tool
def add(a:int,b:int)->int:
    """ADDITION OF TWO NUMBERS"""
    return a+b
@tool
def sub(a:int,b:int)->int:
    """SUBTRACTION OF TWO NUMBERS"""
    return a-b

# TOOL BINDING
llm_with_tools=llm.bind_tools([add,sub])

messages=[]
query=HumanMessage('Help me add 2 and 4')
messages.append(query)

# TOOL CALLING
AI=llm_with_tools.invoke(messages)
print("AI response: ",AI)

messages.append(AI)

tool_call = AI.tool_calls[0]
tool_message=ToolMessage(content=str(tool_call),
            name=tool_call['name'],
            tool_call_id=tool_call['id'])

messages.append(tool_message)

final_response=llm_with_tools.invoke(messages)
print(final_response)
print(final_response.name)
print(final_response.content)