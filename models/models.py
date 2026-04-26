from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from database import Base 

class Advisor(Base):
    __tablename__ = "advisors"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String(100), index=True)
    brand = Column(String(100))
    lokasi_store = Column(String(150))

    feedbacks = relationship("Feedback", back_populates="advisor")

class Feedback(Base):
    __tablename__ = "feedbacks"

    id = Column(Integer, primary_key=True, index=True)
    advisor_id = Column(Integer, ForeignKey("advisors.id"))
    nama_klien = Column(String(100))
    rating = Column(Integer)
    komentar = Column(Text)

    advisor = relationship("Advisor", back_populates="feedbacks")

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    password = Column(String(255))