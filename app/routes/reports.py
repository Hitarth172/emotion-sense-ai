from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database import get_db

from app.models import User
from app.models import EmotionAnalysis

from app.services.report_service import (
    generate_emotion_report
)

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.post("/{user_id}")
def generate_report(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    history = (
        db.query(EmotionAnalysis)
        .filter(
            EmotionAnalysis.user_id == user_id
        )
        .all()
    )

    report = generate_emotion_report(
        history
    )

    return {
        "user_id": user_id,
        "report": report
    }