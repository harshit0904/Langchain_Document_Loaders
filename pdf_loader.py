from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from secret_key import api_key


loader = PyPDFLoader('dl_curriculum.pdf')

docs = loader.load()

model = ChatOpenAI(api_key=api_key)

prompt = PromptTemplate(
    template = 'wite summary on this pdf \n {pdfname}',
    input_variables=['pdfname']
    )

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({'pdfname' : docs[0].page_content})

print(result)

print(docs)

print(len(docs))

print(docs[0].page_content)