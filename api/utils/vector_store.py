# api/utils/vector_store.py

import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain.docstore.document import Document

def chunk_and_store_transcript(transcript, db_path="faiss_index"):
    # Split transcript into chunks
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    texts = text_splitter.split_text(transcript)

    # Convert to LangChain documents
    docs = [Document(page_content=text) for text in texts]

    # Use HuggingFace embeddings (no API key required)
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    # Create FAISS index and save locally
    db = FAISS.from_documents(docs, embeddings)
    db.save_local(db_path)
