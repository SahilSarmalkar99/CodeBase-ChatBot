import os
from langchain_community.document_loaders import TextLoader, PyPDFLoader, Docx2txtLoader
from GenAIBot import bot 

def fileBot(file_paths, query):
    docs = []

    for file_path in file_paths:
        ext = os.path.splitext(file_path)[1].lower()

       
        if ext in [".txt", ".py", ".cpp", ".js", ".java", ".html", ".css", ".json", ".xml", ".md"]:
            loader = TextLoader(file_path)
        elif ext == ".pdf":
            loader = PyPDFLoader(file_path)
        elif ext == ".docx":
            loader = Docx2txtLoader(file_path)
        else:
            print(f"Skipping unsupported file: {file_path}")
            continue

        docs.extend(loader.load())

    if not docs:
        return "No valid documents found in uploaded files."


    texts = [doc.page_content for doc in docs]
    
    res = bot(texts, query)
    return res
