# to read content from Csv files
from langchain_community.document_loaders import CSVLoader

loader = CSVLoader('demo_file.csv')

docs = loader.load()

print(len(docs))

print(docs[3].page_content)

