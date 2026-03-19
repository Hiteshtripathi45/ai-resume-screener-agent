from agent import create_agent
from tools import search, score_resume
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage , SystemMessage ,ToolMessage
load_dotenv()


tools=[search, score_resume]
agent=create_agent(tools)

history=[]

history.append(SystemMessage(content="""You are a resume screener agent. Your task is to analyze resumes against job descriptions and provide insights on skills, experience, score it and improvement suggestions and you can also search the resume for specific information when asked.""" ))

while True:
    user_input=input("welcome to resume screener agent ,how can i help you? you can ask a question about resume or post job description to score the resume: ")
    if user_input.lower()=="exit":
        print("goodbye!")
        break
    history.append(HumanMessage(content=user_input))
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
    print(f"\nAgent: {final_response.content}\n")