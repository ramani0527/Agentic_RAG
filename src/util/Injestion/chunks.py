from langchain.text_splitter import RecursiveCharacterTextSplitter
from scraper import scrape_urls
docs = scrape_urls()
def chunk_documents(docs, chunk_size=500, chunk_overlap=50):
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return splitter.split_documents(docs)



