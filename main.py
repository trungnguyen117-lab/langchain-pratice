from dotenv import load_dotenv
from langchain.agents import create_agent

from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langchain_tavily import TavilySearch
from typing import List
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
load_dotenv()

class Source(BaseModel):
    """Schema for a source used by agent"""

    url: str = Field(description="URL link of resource used to generate answer")

class FinalResponse(BaseModel):
    """Schema for agent response with answer and sources"""

    answer: str = Field(description="AI agent answer to user query")
    sources: List[Source] = Field(default_factory=list, description="List of source used to answer")

def main():

    llm = ChatOpenAI(model="gpt-5.4-mini", temperature=0)
    agent = create_agent(model=llm, tools=[TavilySearch()], response_format=FinalResponse)

    result = agent.invoke({"messages": HumanMessage(content="Who is Elon Musk?")})
    print(result)

if __name__ == "__main__":
    main()