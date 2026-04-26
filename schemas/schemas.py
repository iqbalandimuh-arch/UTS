from pydantic import BaseModel
from typing import List, Optional

class AdvisorBase(BaseModel):
    nama: str
    brand: str
    lokasi_store: str

class AdvisorCreate(AdvisorBase):
    pass

class AdvisorResponse(AdvisorBase):
    id: int

    class Config:
        from_attributes = True


class FeedbackBase(BaseModel):
    nama_klien: str
    rating: int
    komentar: str

class FeedbackCreate(FeedbackBase):
    advisor_id: int

class FeedbackResponse(FeedbackBase):
    id: int
    advisor_id: int

    class Config:
        from_attributes = True

class AdvisorWithFeedbacksResponse(AdvisorResponse):
    feedbacks: List[FeedbackResponse] = []


class UserCreate(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str