
# DUCK DUCK GO SEARCH RESULTS BUILT-IN TOOLS
'''
from langchain_community.tools import DuckDuckGoSearchResults
search = DuckDuckGoSearchResults()
result = search.invoke('What is today new about FIFA ')
print(result)
print(search.name)
print(search.description)
print(search.args)
'''
# SHELL TOOL BUILT-IN TOOLS
'''
from langchain_community.tools import ShellTool
shell=ShellTool()
#result=shell.invoke('whoami')
#print(result)
'''


###-------------- CUTOMS TOOLS ---------------###
"""
from langchain_community.tools import tool
@tool
def multiply(a:int,b:int) -> int:
    '''This Tools helps in Multiplying the two provided numbers'''
    return a*b

result=multiply.invoke({'a':2,'b':3})
print(result)
print(multiply.name)
print(multiply.description)
print(multiply.args)
"""

#### ---------------- STRUCTURED TOOLS -----------------######
'''
from langchain.tools import StructuredTool
from pydantic import BaseModel,Field

class MultiplyInput(BaseModel):
    a:int=Field(required=True,description='First integer to add')
    b:int=Field(required=True,description='Second integer to add')

def multiply_func(a:int,b:int)->int:
    return a*b

multiply_tool=StructuredTool.from_function(
    func=multiply_func,
    name='multiply',
    description="This tools helps in multiplying using Structured tools",
    args=MultiplyInput
)
result=multiply_tool.invoke({'a':2,'b':3})
print(result)
print(multiply_tool.name)
print(multiply_tool.description)
print(multiply_tool.args)
'''

from langchain_core.tools import tool
@tool
def add(a:int,b:int)->int:
    '''ADDING TWO NUMBERS'''
    return a+b
@tool
def sub(a:int,b:int)->int:
    '''Subtract TWO NUMBERS'''
    return a-b
@tool
def mult(a:int,b:int)->int:
    '''Multiply TWO NUMBERS'''
    return a*b
@tool
def div(a:int,b:int)->int:
    '''Divide TWO NUMBERS'''
    return a/b

class Mathtoolkit:
    def get_tools(self):
        return[add,sub,mult,div]

toolkit=Mathtoolkit()
tools=toolkit.get_tools()

for tool in tools:
    print(tool.name,"->",tool.description)