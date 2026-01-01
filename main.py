from fastapi import FastAPI
from app.routers.auth import auth_router
from app.config.singletons import app_manager
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    await app_manager.init_app()
    yield
    await app_manager.close_app()


app = FastAPI(lifespan=lifespan)


@app.get("/")
async def read_root():
    return {"Hello": f"{await app_manager.database_manager.print_schema()}"}


app.include_router(auth_router)
