from functools import lru_cache
from random import randint

from app.events.domain import EventDomain


class EventsService:

    def __init__(self):
        print("Service created")
        self.events: list[EventDomain] = []

    def get_event(self, event_id: int):
        return next((e for e in self.events if e.id == event_id), None)

    def get_all_events(self):
        return [e for e in self.events]

    def create_event(self, event: EventDomain):
        event.id = randint(1, 10000)
        self.events.append(event.model_copy(deep=True))
        return event

    def update_event(self, event: EventDomain):
        event_for_update = next((e for e in self.events if event.id == e.id), None)
        if event_for_update is not None:
            for field in event.model_fields:
                setattr(event_for_update, field.name, getattr(event, field.name))
            return event_for_update
        else:
            raise Exception("Event not found")


@lru_cache
def get_events_service():
    return EventsService()
