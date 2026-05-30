from fastapi import FastAPI
from app.routes.user_routes import router

app = FastAPI(
    title="device_systems",
    version="1.0"
)

app.include_router(router)


@app.get("/")
def home():
    return {"message": "API device_systems funcionando"}