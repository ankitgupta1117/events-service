from typing import Optional, List

from pydantic import BaseModel, Field

from app.events.domain import EventDomain


class EventBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    duration_mins: int = Field(..., ge=1)


class EventResponse(EventBase):
    id: int = Field(...)
    is_active: bool = Field(True)

    def to_domain(self) -> EventDomain:
        return EventDomain.model_validate(self.model_dump())

    @staticmethod
    def from_domain(event: EventDomain):
        return EventResponse.model_validate(event.model_dump())


class EventRequest(EventBase):
    def to_domain(self) -> EventDomain:
        return EventDomain.model_validate(self.model_dump())


class EventList(BaseModel):
    items: List[EventResponse]
    total: int
