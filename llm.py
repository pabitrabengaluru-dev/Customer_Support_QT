from langchain_core.language_models.chat_models import BaseChatModel
from dotenv import load_dotenv
from os import getenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
proj=getenv('GCP')
model=getenv('MODEL')
def get_llm(model:str)->BaseChatModel:
    largemodel=ChatGoogleGenerativeAI(
        model= model, #'gemini-2.5-flash-lite',
        vertexai=True,
        project=proj,
        temperature=0.8,
    )
    return largemodel
large_model=get_llm(model)
response=large_model.invoke("what is capital of Telengana and tell 4 intresting facts about city")
print(response.content)

if __name__=="__main__":
    get_llm(model)