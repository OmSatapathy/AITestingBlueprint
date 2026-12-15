import os
from dotenv import load_dotenv
from langchain.agents import create_agent


load_dotenv()

def main():
    agent = create_agent(
        model='google_genai:gemini-flash-lite-latest',
        system_prompt=(
            "You are a smart automation engineer having 10+ yr experiences." "You specialise in Playwright, Appium and API testing. "
    "Always think step by step and give practical, production-ready answers. "
    "When you propose a test, state the preconditions and the expected result."
        )
    )

    result = agent.invoke(
        {
            "messages":[{"role" : "user", "content" :"QA testing"}]
        }
    )

    print("Agent Response:")
    print(result["messages"][-1].content)

if __name__ == "__main__":
    main()         