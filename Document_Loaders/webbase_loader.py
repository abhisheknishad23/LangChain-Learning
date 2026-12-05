from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

prompt = PromptTemplate(
    template='Answer the following question \n {question} from the following text poem \n {poem}',
    input_variables=['question','text']
)

parser = StrOutputParser()

url = 'https://www.amazon.in/sspa/click?ie=UTF8&spc=MTo4OTc4NDkyMjgzMTg4NzY5OjE3OTYzNTg5MDc6c3BfYXRmOjMwMTU4MzI4ODQyODIzMjo6MDo6&url=%2FQuadcopter-Interest-Waypoints-Headless-Batteries%2Fdp%2FB0HNNYNZGC%2Fref%3Dsr_1_2_sspa%3Fcrid%3D3V6113QO7Z3VJ%26dib%3DeyJ2IjoiMSJ9.2ANdW-3iLQZfuMsL_NJnniW1514AO3-FGw-9ToQGkCEp7LexagbTYQxKtIQ5HRH8hk0yxOQwAtgKt-OVgiPjVjSJMGXPLLVNuw6iT1uLyyg7MLLS9oPVYxW1dxY5BUNtDvtLDixwON5CaL6H4YGT1m7yugoJBDx7URi83yPaCC1Dx-jy8iAZ-ozZ9jVdKSYS0llotRKIxlMYYrcq0JlDyF3iUhtJhN_5SywU6lG-Yfi-Swwg7AzXXMWz4I0L2N4kYwQiuGZPQEi0ddz0EWVWLMG9rRgNPj52DmAa7G77hmk.CseBuJodXmbTIxwNlPSgCB9GK6B4jCp6lEzpMPwHFYc%26dib_tag%3Dse%26keywords%3Ddji%2Bair%2B3s%26nsdOptOutParam%3Dtrue%26qid%3D1796358907%26sprefix%3Ddji%2Bair%2B3s%2B%252Caps%252C370%26sr%3D8-2-spons%26aref%3DQF7AzUWgks%26sp_csd%3Dd2lkZ2V0TmFtZT1zcF9hdGY%26psc%3D1&aref=QF7AzUWgks&sp_cr=ZAZ'
loader = WebBaseLoader(url)

docs = loader.load()

chain = prompt | model | parser

print(chain.invoke({'question':'what is the price this product?', 'text':docs[0]}))