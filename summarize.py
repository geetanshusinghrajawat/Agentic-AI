from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage,HumanMessage,SystemMessage
from dotenv import load_dotenv
load_dotenv()

model=ChatGroq(model='llama-3.1-8b-instant')
speech='''John Cena's core motivational philosophy revolves around his iconic mantra, "Never Give Up," 
which serves as a blueprint for personal accountability and resilience. 
He emphasizes that true character is not defined when everything is going perfectly, 
but rather when your back is against the wall and you face devastating failure. 
Cena teaches that while failure is deeply personal and painful, it presents a clear crossroad where you must 
choose either to stay down or to dust yourself off and stand back up. 
He advocates for a mindset of "earning the sunset" every single day, which means waking up with a defined purpose, 
staying incredibly humble, and pushing through discomfort to ensure you are useful to yourself and others. 
Instead of blaming external circumstances, his speeches urge you to take full ownership of your mistakes, 
view setbacks as essential teaching moments, and consistently apply the values of hustle, loyalty, 
and respect to achieve long-term growth.When everything is going your way, it is incredibly easy to 
walk around with your head held high and pretend you have it all figured out. But the truth is, smooth seas 
do not make skilled sailors, and easy days do not build character. True character—the actual DNA of who you 
are—is forged in the absolute darkest moments when things go completely wrong, your plans shatter, and your back 
is pushed flat against the wall. Failure is an agonizingly painful, deeply personal, and isolating experience that 
will completely knock the wind out of your lungs. In that precise moment of defeat, when you are staring at the floor 
and the weight of the world is crushing you, you are presented with a definitive, unavoidable crossroad where you have 
exactly two choices: you can choose to stay down, feel sorry for yourself, and let adversity define your limits, or you can 
choose to find a spark deep within yourself, dust your knees off, and force yourself back up on your feet. Choosing to stand 
back up does not mean the pain magically disappears, but it means you refuse to let that pain dictate your future. You have to
take absolute, unyielding ownership of your life, stop looking around for scapegoats, and stop blaming external circumstances 
or other people for your current position. If you want to change your reality, you have to look directly in the mirror, accept
full responsibility for your mistakes, and transform those brutal setbacks into the very fuel that drives your comeback. You
must commit to a mindset of earning the sunset every single day, which means waking up every morning with an intentional 
purpose, remaining aggressively humble, and consistently executing the work even when you are exhausted, discouraged, or 
completely unmotivated. It is about committing to the unglamorous, repetitive daily grind of hustle, loyalty, and respect
—hustling harder than anyone else expects you to, staying fiercely loyal to your ultimate vision, and respecting the 
grueling process it takes to get there. Never let a bad day, a bad week, or a monumental loss convince you that you are 
'''

#chat_message=[
#    SystemMessage(content='You are an expert with expertise in summarizing provided text'),
#    HumanMessage(content=f'Please provide a short and concise summary for the provided text: {speech}')]

# print(model.get_num_tokens(speech))

#response=model.invoke(chat_message)
#print(response.content)


from langchain_classic.chains import LLMChain 
from langchain_core.prompts import PromptTemplate

generic_prompt='''Summarize the following text :{text} to be concise in this language: {language}'''
prompt=PromptTemplate(template=generic_prompt,input_variables=['text','language'])
complete_prompt=prompt.format(text=speech,language='hindi')

# print(model.get_num_tokens(complete_prompt))
chain=LLMChain(llm=model,prompt=prompt)

response=chain.invoke({'text':speech,'language':'hindi'})

print(response)