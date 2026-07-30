from langchain_community.document_loaders import PyPDFLoader
from langchain_classic.chains.summarize import load_summarize_chain
from langchain_core.prompts import PromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

model=ChatGroq(model='llama-3.1-8b-instant')
loader=PyPDFLoader('temporary.pdf')
docs=loader.load()

splitter=RecursiveCharacterTextSplitter(chunk_size=2000,chunk_overlap=200)
docs=splitter.split_documents(docs)

prompt=PromptTemplate(template='Write a detailed summary of the following text: \n {text}',input_variables=['text'])

chain=load_summarize_chain(llm=model,chain_type='map_reduce',map_prompt=prompt,combine_prompt=prompt,verbose=True)
response=chain.run(docs)
print(response)



