import os
import asyncio
import os
from dotenv import load_dotenv
from langchain.agents import create_agent

load_dotenv()


agent= create_agent(
        model=f"groq:{'openai/gpt-oss-120b'}",
        system_prompt=(
            " You are expert automation expert" "explain each concept in 20 words"
        ),
    )

questions =[
        {"id": 0, "topic": "LLM Eval", "prompt": "What is llm Eval?"},
        {"id": 1, "topic": "Smoke Testing", "prompt": "What is smoke testing?"},
        {"id": 2, "topic": "Sanity Testing", "prompt": "What is sanity testing?"},
        {"id": 3, "topic": "Regression Testing", "prompt": "What is regression testing?"},
    ]


async def main():
    results = await asyncio.gather(
    *[
        agent.ainvoke({
            "messages": [
                {"role": "user", "content": q["prompt"]}
            ]
        })
        for q in questions
    ]
)

    for q, result in zip(questions, results):
        print(f"{q['id']}. {q['topic']}")
        print(result["messages"][-1].content)

asyncio.run(main())