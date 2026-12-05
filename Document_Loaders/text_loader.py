from langchain_community.document_loaders import TextLoader   
#loader = TextLoader('cricket.txt', encoding='utf-8')
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

prompt = PromptTemplate(
    template='Write a summary for the following poem \n {poem}',
    input_variables=['poem']
)

parser = StrOutputParser()

from langchain_core.documents import Document

with open("cricket.txt", encoding="utf-8") as f:
    content = f.read()

docs = [Document(page_content=content, metadata={"source": "cricket.txt"})]   

#docs = loader.load()
# print(type(docs))
# print(len(docs))

print(docs)
chain = prompt | model | parser

print(chain.invoke({'poem':docs[0].page_content}))