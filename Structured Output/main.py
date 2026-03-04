from typing import Annotated, Optional
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

class Output(BaseModel):
    name: Annotated[str, "Name if the person"]
    age:  Annotated[Optional[str], "age of the person"]
    quit: Annotated[bool, "True if there is a name, else False"]



model = ChatOpenAI(model="gpt-4o-mini")

structured_ouput = model.with_structured_output(Output)



while True:
    ui = input(":- ")
    o = structured_ouput.invoke([SystemMessage('If user eneter something like quit or the does not tell the name, return True on quit'), HumanMessage(ui)])
    print(o)
    if o.quit:
        print("Finished")
        break
    print(o)
