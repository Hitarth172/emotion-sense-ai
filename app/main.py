from fastapi import FastAPI

from app.database import engine
from app.models import Base

# routers
from app.routes.users import router as user_router
from app.routes.analysis import router as analysis_router
from app.routes.reports import router as reports_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Emotion Sense AI",
    description="AI Powered Human Emotion Analysis using Groq",
    version="1.0.0"
)


@app.get("/")
def root():

    return {
        "message": "Emotion Sense AI Running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


app.include_router(user_router)

app.include_router(analysis_router)

app.include_router(reports_router)