import os
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader, Docx2txtLoader

def load_documents(path="C:/Users/Barat/OneDrive/Desktop/rag_llm project/teaching_robot/data/docs"):
    docs = []
    for file in Path(path).glob("*"):
        if file.suffix == ".pdf":
            docs.extend(PyPDFLoader(str(file)).load())
        elif file.suffix == ".txt":
            docs.extend(TextLoader(str(file)).load())
        elif file.suffix == ".docx":
            docs.extend(Docx2txtLoader(str(file)).load())
    
    if not docs:
        print("⚠️ No documents found in data/docs!")
    return docs