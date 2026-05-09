from fastapi import FastAPI

from app.websocket.routes import router

app = FastAPI()
app.include_router(router)

@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
