from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path='books',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

docs = loader.lazy_load() # lazy_load() method returns a generator that yields documents one at a time, instead of loading all documents into memory at once. This is useful when dealing with large collections of documents, as it allows for more efficient memory usage.

for document in docs:
    print(document.metadata)

