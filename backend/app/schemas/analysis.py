"""Pydantic schemas for analysis requests/responses"""
from pydantic import BaseModel, Field
from datetime import datetime
from uuid import UUID
from typing import Optional, Dict, Any
from enum import Enum


class AnalysisType(str, Enum):
    EDA = "eda"
    SENTIMENT = "sentiment"
    PREDICTION = "prediction"
    RECOMMENDATION = "recommendation"


class AnalysisRequest(BaseModel):
    dataset_id: UUID
    parameters: Dict[str, Any] = Field(default_factory=dict)


class AnalysisResponse(BaseModel):
    id: UUID
    dataset_id: UUID
    analysis_type: str
    status: str
    created_at: datetime
    started_at: Optional[datetime]
    completed_at: Optional[datetime]

    class Config:
        from_attributes = True


class AnalysisDetailResponse(AnalysisResponse):
    parameters: Optional[Dict[str, Any]]
    error_message: Optional[str]
