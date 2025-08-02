# api/utils/rag_chain.py
import os
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.chat_models import ChatOpenAI  # Use this for Groq compatibility

def load_rag_chain(db_path="faiss_index"):
    # Load local vector DB with HuggingFace sentence transformer embeddings
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = FAISS.load_local(
    db_path,
    embeddings,
    allow_dangerous_deserialization=True
)

    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    # Use Groq as an OpenAI-compatible backend
    llm = ChatOpenAI(
        openai_api_key=os.getenv("GROQ_API_KEY"),
        openai_api_base="https://api.groq.com/openai/v1",
        model_name="llama3-70b-8192",  # ✅ VALID Groq model
        temperature=0
    ) # type: ignore

    qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
    return qa_chain
