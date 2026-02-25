from typing import List, Annotated

from fastapi import APIRouter, Depends
from fastapi import HTTPException

from app.events.api.models import EventRequest, EventResponse
from app.events.service.events_service import EventsService, get_events_service

router = APIRouter(
    prefix="/events",
    tags=["events"],
    responses={404: {"description": "Not found"}}
)


@router.get("/{event_id}", response_model=EventResponse)
async def get_event_by_id(event_id: int,
                          events_service: Annotated[EventsService, Depends(get_events_service)]):
    event = events_service.get_event(event_id)
    print("Returning from get_event_by_id", event)
    if event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return EventResponse.from_domain(event)


@router.post("/", response_model=EventResponse)
async def create_new_event(event: EventRequest,
                           events_service: Annotated[EventsService, Depends(get_events_service)]):
    new_event = events_service.create_event(event.to_domain())
    return EventResponse.from_domain(new_event)


@router.get("/", response_model=List[EventResponse])
async def get_all_events(events_service: Annotated[EventsService, Depends(get_events_service)]):
    return [EventResponse.from_domain(e) for e in events_service.get_all_events()]
