import os
from langchain.tools import tool
from langchain.agents import create_agent
import requests
import re
from dotenv import load_dotenv

load_dotenv()

HEADERS = {"User-Agent": "Mozilla/5.0"}

@tool
def search_tool(query : str)->str:

    """ Search web api to get title of the page"""
    try:
        res=requests.get("https://html.duckduckgo.com/html/",params={"q": query}, headers=HEADERS, timeout=10)
        match = re.search(r"<title>(.*?)</title>", res.text, re.S)
        return match.group(1).strip() if match else "No title found"
    except Exception:
        return "Error performing search"

    
agent = create_agent(
    model="google_genai:gemini-flash-lite-latest",
    tools=[search_tool],  # pass both tools in the list
    system_prompt=(
        "You are a helpful automation testing assistant. "
        "Use the available tools to search the web and fetch content when needed."
    ),
)


result = agent.invoke({"messages": [{"role": "user","content": "Search for the latest Playwright automation testing news."}]})
print(f"Agent: {result['messages'][-1].content}")