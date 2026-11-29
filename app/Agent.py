
from pathlib import Path

from langchain.agents import create_agent
from langchain_ollama import ChatOllama



llm = ChatOllama(
    model="qwen3:1.7b",
    temperature=0,
    reasoning=False,
    num_ctx=2048,   
    num_predict=150,
    keep_alive="1h"
)

agent = create_agent(
    llm,
    system_prompt=Path("app/prompts/LumiSysPrompt.txt").read_text(encoding="utf-8")
)
user_msg = input("Enter Msg: ")
while user_msg!="/bye":
    resp = agent.invoke({"messages": [(user_msg)]})
    print(f"AI Message : {resp["messages"][-1].content}")
    user_msg = input("Enter Msg: ")