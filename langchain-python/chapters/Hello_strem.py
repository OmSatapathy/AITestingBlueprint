import os
from langchain.agents import create_agent

from dotenv import load_dotenv
from groq import Groq
from langchain_groq import ChatGroq

load_dotenv()

def main():
   
  
   agent = create_agent(model=f"groq:{'openai/gpt-oss-120b'}")
   query = input("Ask any question")
   print("\n String response")
   for token, metadata in agent.stream(
    {
      "messages":[
      {"role": "system", "content": "You are a software testing instructor."},
       {"role": "user", "content": "Explain LLM Eval in 3000 words blog"},
      ]
    },
     stream_mode="messages",
  ):
     print(token.text, end="", flush=True)
   print()

if __name__ == "__main__":
    main()     
