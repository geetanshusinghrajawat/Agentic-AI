from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import os
load_dotenv()

HF_TOKEN=os.getenv("HF_TOKEN")

client=InferenceClient(
    model='meta-llama/Llama-3.1-8B-Instruct',
    token=HF_TOKEN
)

## Inference Client---> Initialize a connection to the specific model hosted on Huggingface server
## Mistral 7b---> Chat Style ---> Similar to ChatGPT

prompt='what is machine learning ?'
response=client.chat_completion(
    model='meta-llama/Llama-3.1-8B-Instruct',
    messages=[
        {'role':'user','content':prompt}
    ],
    max_tokens=150,
    temperature=0.7
)

print(response)
