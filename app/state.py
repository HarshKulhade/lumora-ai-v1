from typing import TypedDict, Literal


class LumiState(TypedDict, total=False):
    message: str
    generatedResp: str
    response: str

    input_safe: bool
    output_safe: bool

    risk_category: str
    generation_failed: bool

    status: Literal["success","fallback","error"]


