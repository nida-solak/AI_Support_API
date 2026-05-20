
from pydantic import BaseModel, Field

class TicketRequest(BaseModel):
    message: str = Field(..., example="I was charged twice for my subscription.")

class TicketResponse(BaseModel):
    intent: str
    sentiment: str
    urgency: str
    department: str
    summary: str