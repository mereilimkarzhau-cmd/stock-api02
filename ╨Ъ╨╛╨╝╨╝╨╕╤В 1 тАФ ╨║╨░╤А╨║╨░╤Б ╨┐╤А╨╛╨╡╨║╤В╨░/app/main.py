from fastapi import FastAPI

app = FastAPI(
    title="Stock API",
    description="REST API для учёта товаров на складе малого бизнеса",
    version="0.1.0",
)


@app.get("/health", tags=["system"])
def health() -> dict:
    return {"status": "ok"}
