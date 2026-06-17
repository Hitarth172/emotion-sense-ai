from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database import get_db

from app.models import User
from app.models import EmotionAnalysis

from app.schemas import EmotionRequest

from app.services.groq_service import analyze_emotion

router = APIRouter(
    prefix="/analysis",
    tags=["Emotion Analysis"]
)


@router.post("/")
def analyze(
    request: EmotionRequest,
    db: Session = Depends(get_db)
):

    user = (
        db.query(User)
        .filter(User.id == request.user_id)
        .first()
    )

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    result = analyze_emotion(
        request.text
    )

    analysis = EmotionAnalysis(
        user_id=request.user_id,
        text=request.text,
        emotion=result["emotion"],
        sentiment=result["sentiment"],
        confidence=result["confidence"],
        explanation=result["explanation"]
    )

    db.add(analysis)

    db.commit()

    db.refresh(analysis)

    return {
        "message": "Analysis completed",
        "data": result
    }


@router.get("/history/{user_id}")
def get_history(
    user_id: int,
    db: Session = Depends(get_db)
):

    history = (
        db.query(EmotionAnalysis)
        .filter(
            EmotionAnalysis.user_id == user_id
        )
        .all()
    )

    return history