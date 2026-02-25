from .api.events_api import router as events_router
from .domain import get_mock_event

# from .events_api import router as events_router

__all__ = [events_router]
