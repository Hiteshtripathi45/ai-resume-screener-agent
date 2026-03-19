from agent import create_agent
from tools import search, score_resume
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage , SystemMessage ,ToolMessage
load_dotenv()
import streamlit as st


tools=[search, score_resume]
agent=create_agent(tools)
st.title("AI Resume Screener")
st.write("Paste a job description and I'll score your resume against it.")

history=[]

history.append(SystemMessage(content="""You are an expert resume screener.
When user pastes a job description, IMMEDIATELY call score_resume tool.
Do NOT call search_resume first.
Do NOT say you will do something - just do it.
Always provide match score, strengths, missing skills, and suggestions."""))


job_description=st.text_area("Enter Job Description:" ,height=200 , placeholder="Paste the job description here...")

if st.button("score resume"):
    if job_description:
        with st.spinner("Analyzing resume..."):
            history.append(HumanMessage(content=job_description))
            response=agent.invoke(history)
            history.append(response)

            for tool_call in response.tool_calls:
                if tool_call["name"] == "search":
                    result = search.invoke(tool_call["args"])
                elif tool_call["name"] == "score_resume":
                    result = score_resume.invoke(tool_call["args"])

                history.append(ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call["id"]
                ))

            final_response = agent.invoke(history)
            history.append(final_response)
            st.subheader("Resume Analysis:")
            st.write(final_response.content)
