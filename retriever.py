import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI , OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma

load_dotenv()

def retrieve_doc():
    with open("resume.txt", "r") as file:
        resume_content = file.read()



    splitter=RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks=splitter.split_text(resume_content)


    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.9)

    embeddings=OpenAIEmbeddings()

    vectordb=Chroma.from_texts(chunks, embedding=embeddings)


    return vectordb.as_retriever()