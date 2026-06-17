from pydantic import BaseModel
from pydantic import EmailStr


# ---------------------
# USER SCHEMAS
# ---------------------

class UserCreate(BaseModel):
    name: str
    email: EmailStr


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes = True


# ---------------------
# EMOTION REQUEST
# ---------------------

class EmotionRequest(BaseModel):
    user_id: int
    text: str


# ---------------------
# EMOTION RESPONSE
# ---------------------

class EmotionResponse(BaseModel):
    emotion: str
    sentiment: str
    confidence: float
    explanation: str


# ---------------------
# INSIGHT RESPONSE
# ---------------------

class InsightResponse(BaseModel):
    summary: str