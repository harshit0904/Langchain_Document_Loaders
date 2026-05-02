from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from secret_key import api_key

model = ChatOpenAI()

prompt = PromptTemplate(
    template = 'write a summary for following poem \n {poem}',
    input_variables=['poem']
)

parser = StrOutputParser()

loader = TextLoader('cricket.txt',encoding = 'UTF-8')

docs = loader.load()

chain = prompt | model | parser

result = chain.invoke({'poem' : docs[0].page_content})

print(result)

print(type(docs))

print(len(docs))

print(docs[0])