import os
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain_groq import ChatGroq
load_dotenv()

def main():
  
  agent =  create_agent(model='google_genai:gemini-flash-lite-latest',)
  query = input("Ask your question: ")
  result =agent.invoke({"messages" :[("user",query)]})
  print(result["messages"][-1].text)

if __name__ == "__main__":
    main()  
    