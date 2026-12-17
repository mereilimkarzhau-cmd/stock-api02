from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import init_db


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="Stock API",
    description="REST API для учёта товаров на складе малого бизнеса",
    version="0.2.0",
    lifespan=lifespan,
)


@app.get("/health", tags=["system"])
def health() -> dict:
    return {"status": "ok"}
