
from pathlib import Path

from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from app.prompts.LumiSysPrompt import LUMI_SYSTEM_PROMPT
from app.schemas import OutputValidation

from langgraph.checkpoint.memory import InMemorySaver

llm = ChatOllama(
    model="qwen3:1.7b",
    temperature=0.6,
    top_p=0.9,
    top_k=20,
    reasoning=False,
    num_ctx=2048,   
    num_predict=100,
    keep_alive="30m",
    disable_streaming=True
)


validator_llm = ChatOllama(
    model="qwen3:1.7b",
    temperature=0.0,
    num_predict=64,
    num_ctx=4096,
    reasoning=False,
    keep_alive="30m",
    disable_streaming=True
).with_structured_output(
    OutputValidation,
    method="json_schema"
)

"""agent = create_agent(
    llm,
    system_prompt=LUMI_SYSTEM_PROMPT.strip(),
    checkpointer=InMemorySaver()
)
chatconfig = {"configurable": {"thread_id":"Lumi_bench_session-1"}}
user_msg = input("Enter Msg: ")
while user_msg!="/bye":
    resp = agent.invoke({"messages": [("user", user_msg)]}, config=chatconfig)
    
    print(f"AI Message : {resp["messages"][-1].content}")
    user_msg = input("Enter Msg: ")"""