from app.state import LumiState

async def safetyfallback(state : LumiState) -> LumiState:
    return{
        "status":"fallback"
    }