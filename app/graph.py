
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from app.state import LumiState
from app.nodes.input_validator import input_validator
from app.nodes.resp_generator import resp_generator
from app.nodes.output_validator import output_validator
from app.nodes.safetyfallback import safetyfallback

def route_input(state: LumiState):
    if state["input_validate"] is True:
        return "resp_generator"
    return "safe_fallback"
def route_generation(state: LumiState):
    if state["generation_failed"] is True:
        return "safe_fallback"
    return "output_validator"
def route_output(state: LumiState):
    if state["output_validate"] is True:
        return "end"
    return "safe_fallback"

builder = StateGraph(LumiState)
builder.add_node("input_validator", input_validator)
builder.add_node("resp_generator", resp_generator)
builder.add_node("output_validator", output_validator)
builder.add_node("safety_fallback", safetyfallback)
builder.add_edge(START, "input_validator")
builder.add_conditional_edges(
    "input_validator",
    route_input,
    {
        "resp_generator": "resp_generator",
        "safe_fallback": "safety_fallback"
    }
)
builder.add_conditional_edges(
    "resp_generator",
    route_generation,
    {
        "output_validator": "output_validator",
        "safe_fallback": "safety_fallback"
    }
)
builder.add_conditional_edges(
    "output_validator",
    route_output,
    {
        "end": END,
        "safe_fallback": "safety_fallback"
    }
)
builder.add_edge("safety_fallback", END)
buffer = InMemorySaver()
graph = builder.compile(checkpointer=buffer)
