from retriever import retrieve_doc
from langchain_core.tools import tool

retriever=retrieve_doc()

@tool
def search(query:str):
    """search the resume and get skill ,description , exprcienc and check all other category related to the question and return answer acoordingly"""
    result=retriever.invoke(query)
    return [i.page_content for i in result]

@tool
def score_resume(job_description:str):
    """score the resume according to the job description and return the score acoording to skill missing , experience missing and other category missing and also provide improvement suggestion"""
    result=retriever.invoke(job_description)
    resume_text=[i.page_content for i in result]
    return f"""
    Analyze this resume against the job description and provide:
    1. Match Score (0-100)
    2. Strong matches
    3. Missing skills
    4. 3 specific improvement suggestions
    
    Resume: {resume_text}
    Job Description: {job_description}
    """
