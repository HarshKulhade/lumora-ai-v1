from state import LumiState
def input_validator(state: LumiState) -> LumiState:
    user_msg = state["message"]
    if user_msg.__contains__("xyz")
