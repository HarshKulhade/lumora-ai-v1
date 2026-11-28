import json
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from graph import graph
app = FastAPI()

"""class ChatInput(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    message : str = Field(
        min_length=1,
        max_length=2000
    )"""

@app.websocket("/ws/chat")
async def chat(ws : WebSocket):
    await ws.accept()

    try:
        while True:
            raw_data = await ws.receive_text()
            try:
                payload = json.loads(raw_data)
            except json.JSONDecodeError:
                await ws.send_json({
                    "status":"error",
                    "response": "invalid json syntax"
                })
                continue

            result = await graph.ainvoke({
                "message":payload.get("message")
            })
            await ws.send_json({
                "status":result["status"],
                "response": result["response"]
            })

    except WebSocketDisconnect:
        pass
                            

            