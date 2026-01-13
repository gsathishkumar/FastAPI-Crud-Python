from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlalchemy.ext.asyncio import create_async_engine
from api.router import api_router
import uvicorn
from app_config import settings

# 1. Define the lifespan logic
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Initialize the database engine
    url = "postgresql+asyncpg://{}:{}@{}:{}/{}".format(
        settings.db.user,
        settings.db.password,
        settings.db.host,
        settings.db.port,
        settings.db.name
    )
    print(f'URL >> {url}')
    engine = create_async_engine(url)
    app.state.db_engine = engine
    print("Database engine initialized")
    
    yield  # The application runs here
    
    # Shutdown: Clean up the database engine
    await engine.dispose()
    print("Database engine closed")

# 2. Register lifespan with the app
app = FastAPI(lifespan=lifespan)
app.include_router(api_router, prefix="/api/v1")

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=settings.app_port, reload=True)