import os
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENROUTER")
os.environ["OPENAI_API_BASE"] = "https://openrouter.ai/api/v1"

def bot( text,query):
    
    code_texts = text
    
    splite = RecursiveCharacterTextSplitter(chunk_size = 1000 , chunk_overlap = 200, separators = ["\n\n", "\n", " ", "" , "\nclass ", "\ndef "])

    chunks = splite.create_documents(code_texts)

    # print(f"Total Chunks: {len(chunks)}")

    embedding = HuggingFaceEmbeddings(model_name="jinaai/jina-embeddings-v2-base-code")

    vector_store =FAISS.from_documents(chunks, embedding)

    # print(chunks[0])

    retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k":3})
    # query = "How is the chatbot responding to user queries?"
    # docs = retriever.invoke(query)

    # print(docs)

    prompt = PromptTemplate(
        template = """" You are a helpful assistant.
            Answer ONLY from the provided transcript context.
            If the context is insufficient, just say you don't know.

            {context}
            Question: {question}""",
        input_variables = ["context", "question"]
    )

    docs = retriever.invoke(query)

    context = "".join([doc.page_content for doc in docs])

    final_prompt = prompt.invoke({"context":context, "question":query})

    # print(final_prompt)

    llm = ChatOpenAI(
        model="meta-llama/llama-3.3-70b-instruct:free",
        temperature=0.7
    )


    res = llm.invoke(final_prompt)
    return res.content

    # print(res.content)
