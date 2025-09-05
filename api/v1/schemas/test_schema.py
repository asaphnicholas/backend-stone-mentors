from pydantic import BaseModel


class TestPingResponse(BaseModel):
    message: str


