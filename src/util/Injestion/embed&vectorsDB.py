from sentence_transformers import SentenceTransformer
from scraper import scrape_urls
from chunks import chunk_documents


from langchain.vectorstores import FAISS
import numpy as np

class Embedder:
    def __init__(self, model_name="sentence-transformers/all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embed(self, texts):
        return self.model.encode(texts).tolist()

def build_vectorstore(docs, embedder: Embedder):
    texts = [doc.page_content for doc in docs]
    vectors = embedder.embed(texts)

    # Wrap into LangChain Document objects
    from langchain.schema import Document
    doc_objs = [
        Document(page_content=texts[i], metadata=docs[i].metadata)
        for i in range(len(texts))
    ]

    # Use FAISS via LangChain
    from langchain.embeddings import HuggingFaceEmbeddings
    embedding_model = HuggingFaceEmbeddings(model_name=embedder.model._model_id)
    return FAISS.from_documents(doc_objs, embedding_model)
