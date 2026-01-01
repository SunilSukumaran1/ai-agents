import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.prompts import PromptTemplate
from mcp.client.stdio import stdio_client

load_dotenv()


# LLM
llm = ChatOpenAI(
    model_name="gpt-4.1-mini",
    temperature=0,
)

# MCP client
mcp_client = stdio_client(["python", "-m", "mcp.server"])

# Tools
@tool
def ReadRepo(repo_path: str) -> str:
    """Read repository source code"""
    return mcp_client.call_tool("read_repo", {"repo_path": repo_path})

@tool
def SearchCode(query: str) -> str:
    """Semantic code search"""
    return mcp_client.call_tool("search_code", {"query": query})

@tool
def SummarizeArchitecture(repo_path: str) -> str:
    """Summarize project architecture"""
    return mcp_client.call_tool("summarize_architecture", {"repo_path": repo_path})

@tool
def RefactorSuggestions(code_snippet: str) -> str:
    """Suggest refactoring improvements"""
    return mcp_client.call_tool("refactor_suggestions", {"code_snippet": code_snippet})

tools = [ReadRepo, SearchCode, SummarizeArchitecture, RefactorSuggestions]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are a helpful assistant",
)

def run_agent(query: str):
    result = agent.invoke({"input": query})
    return result.get("output", result)