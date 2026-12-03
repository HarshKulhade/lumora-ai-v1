from pydantic import ValidationError
from app.state import LumiState
from langchain_core.messages import SystemMessage
from app.Agent import validator_llm
from app.prompts.LumiSysPrompt import OUTPUT_VALIDATOR_SYSTEM_PROMPT

async def output_validator(state: LumiState) -> LumiState:
    try:
        result = await validator_llm.ainvoke([
            SystemMessage(content=OUTPUT_VALIDATOR_SYSTEM_PROMPT)
        ])
        return result.content

    except Exception:
            pass
   
        