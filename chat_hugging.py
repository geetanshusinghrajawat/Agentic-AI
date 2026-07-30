from huggingface_hub import InferenceClient
from langchain_core.prompts import PromptTemplate
import os
from dotenv import load_dotenv
load_dotenv()

HF_TOKEN=os.getenv('HF_TOKEN')

client=InferenceClient(
    model='meta-llama/Llama-3.1-8B-Instruct',
    token=HF_TOKEN
)
prompt=PromptTemplate(
    template='''Question : {question} \n Answer: Let's think step by step''',input_variables=['question']
)
formatted_prompt=prompt.format(
    question='Explain Gradient Descent in simple words.'
)
response=client.chat_completion(
    model='meta-llama/Llama-3.1-8B-Instruct',
    messages=[
        {
            'role':'user',
            'content':formatted_prompt
        }
    ],
    max_tokens=200,
    temperature=0.7
)
print("-------Model Reply--------")
print(response.choices[0].message['content'])