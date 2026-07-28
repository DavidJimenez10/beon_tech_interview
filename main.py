from contextlib import asynccontextmanager

from fastapi import FastAPI, Response

from api.routes import test


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

app = FastAPI(
    title="BEON.tech AI Agent API",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(test.router)


@app.get(
    path="/health",
    summary="ping to verify sever is running",
    tags=["health"]
)
async def health():
    """health function

    Args:
        settings (Annotated[Settings, Depends): settings dependency

    Returns:
        Response: _description_
    """
    return Response(content="Working...")
    
