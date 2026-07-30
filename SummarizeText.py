from langchain_community.document_loaders import PyPDFLoader
from langchain_classic.chains.summarize import load_summarize_chain
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

model=ChatGroq(model='llama-3.1-8b-instant')
loader=PyPDFLoader('t1.pdf')
docs=loader.load_and_split()

prompt=PromptTemplate(template='Write a detailed summary of the following text: \n {text}',input_variables=['text'])

chain=load_summarize_chain(llm=model,chain_type='stuff',prompt=prompt,verbose=True)
response=chain.run(docs)
print(response)



