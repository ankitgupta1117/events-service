from typing import Optional

from pydantic import BaseModel, Field


class EventDomain(BaseModel):
    id: Optional[int] = None
    title: str = Field(..., min_length=5, max_length=30)
    description: str = Field(..., min_length=5, max_length=100)
    is_active: bool = False
    duration_mins: int = Field(..., gt=0)


def get_mock_event() -> EventDomain:
    return EventDomain(1, "Sample Event", "Sample description", 100)
