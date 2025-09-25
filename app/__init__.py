from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import stats
from fastapi.openapi.utils import get_openapi


def create_app():
    app = FastAPI()

    origins = [
        "http://localhost:5173",
    ]

    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(stats.router)

    @app.get("/")
    async def root():
        return {"message": "Welcome to CVParser"}

    return app
