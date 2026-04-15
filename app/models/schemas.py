from pydantic import BaseModel, Field, ConfigDict
from typing import List
from datetime import datetime



class ScreeningRequest(BaseModel):
    resume_text: str = Field(min_length=50, description="The full resume text")
    job_description: str  = Field(min_length=20, description="The job description")



class ScreeningResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str 
    score: float
    feedback: str
    timestamp: datetime
    missing_skills: List[str]