from langchain_core.messages import HumanMessage,SystemMessage
from app.state import LumiState
from app.prompts.LumiSysPrompt import LUMI_SYSTEM_PROMPT
from app.Agent import llm

async def resp_generator(state : LumiState) -> LumiState:
    try:
         buffer = state.get("messages",[])[-6:]
         result = await llm.ainvoke([
              SystemMessage(content=LUMI_SYSTEM_PROMPT),
              *buffer,
              HumanMessage(content=state["message"])
         ])
         resp = result.content 
         return{
            "generatedResp" : resp.strip(),
            "generation_failed" : False
         }
    except Exception:
         return{
               "generation_failed" : True
         }


    