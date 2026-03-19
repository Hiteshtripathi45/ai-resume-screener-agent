from langchain_openai import ChatOpenAI


def create_agent(tools):
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.9)
    llm_with_tools=llm.bind_tools(tools)
    return llm_with_tools