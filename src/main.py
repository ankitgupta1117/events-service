from fastapi import FastAPI

from app.events import events_router

server = FastAPI(
    title="Events management API",
    description="Events management Systems for handling events related operations",
    version="0.0.1"
)

server.include_router(events_router)


def start_server():
    import uvicorn
    uvicorn.run("main:server",
                host="0.0.0.0",
                port=8080,
                reload=True,
                # workers=1,
                # loop= "asyncio"
                )


if __name__ == "__main__":
    start_server()
