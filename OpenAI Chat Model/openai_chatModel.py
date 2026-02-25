from langchain_openai import ChatOpenAI                                                 
from dotenv import load_dotenv
import os
load_dotenv()


llm = ChatOpenAI(model="gpt-5-nano", temperature= 0.1)





ai_msg = llm.invoke("Give ma a java code to write a Opps Basic programm")



print(ai_msg.content)