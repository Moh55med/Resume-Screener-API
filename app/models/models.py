from sqlalchemy import Column, String, Float, Text, DateTime, JSON
from app.db.database import Base

class ScreeningJob(Base):
    __tablename__ = "screening_jobs"

    id = Column(String, primary_key=True, index=True)
    score = Column(Float, nullable=False)
    feedback = Column(Text, nullable=False)
    timestamp = Column(DateTime, nullable=False)
    missing_skills = Column(JSON, nullable=False)