
from pydantic import BaseModel, Field
from typing import Literal


# Allowed classification values
TicketCategory = Literal[
    "Billing",
    "Bug Report",
    "Account",
    "Security",
    "Other"
]

TicketPriority = Literal["P1", "P2", "P3", "P4"]

TicketSentiment = Literal[
    "Angry",
    "Frustrated",
    "Neutral",
    "Positive"
]

SupportTeam = Literal[
    "Payments",
    "Engineering",
    "Account Support",
    "Security Team",
    "General Support"
]


# 1. Input for a single ticket
class TicketInput(BaseModel):
    ticket_id: str = Field(
        default="AUTO",
        min_length=1,
        max_length=50
    )

    message: str = Field(
        min_length=5,
        max_length=2000
    )


# 2. Classification output
class TicketAnalysis(BaseModel):
    category: TicketCategory
    priority: TicketPriority
    sentiment: TicketSentiment
    team: SupportTeam
    reply: str


# 3. Complete ticket response
class TicketResponse(BaseModel):
    id: int | None = None
    ticket_id: str
    message: str
    category: TicketCategory
    priority: TicketPriority
    sentiment: TicketSentiment
    team: SupportTeam
    reply: str
    created_at: str | None = None


# 4. Error information for batch processing
class BatchTicketError(BaseModel):
    row: int
    error: str


# 5. Response for multiple tickets
class TicketBatchResponse(BaseModel):
    processed: int
    failed: int
    results: list[TicketResponse]
    errors: list[BatchTicketError]


# 6. Request for editing a drafted reply
class ReplyUpdateRequest(BaseModel):
    reply: str = Field(
        min_length=1,
        max_length=5000
    )


# 7. Category analytics
class TicketVolume(BaseModel):
    category: TicketCategory
    count: int
