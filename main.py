from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_deepseek import ChatDeepSeek
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langchain_tavily import TavilySearch
load_dotenv()

def main():
    llm = ChatDeepSeek(model="deepseek-v4-flash", temperature=0)
    agent = create_agent(model=llm, tools=[TavilySearch()])
    result = agent.invoke({"messages": HumanMessage(content="Who is Elon Musk?")})
    print(result.get("messages")[-1].content)
if __name__ == "__main__":
    main()