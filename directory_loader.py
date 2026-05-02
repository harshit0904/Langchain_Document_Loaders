# if you want to upload multiple document from folder then 

from langchain_community.document_loaders import TextLoader,DirectoryLoader

loader = DirectoryLoader(
    path = 'books',
    glob = '**/*.txt',
    loader_cls=TextLoader,
    loader_kwargs={'encoding': 'utf-8'}
)

## load function will load all documents at once
docs = loader.load()

# instead of this we can use lazy_load function which will load the documnets when we need it
docs = loader.lazy_load()

for document in docs :
    print(document.metadata)
    
print(len(docs))
