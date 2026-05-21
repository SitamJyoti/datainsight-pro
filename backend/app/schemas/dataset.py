"""Pydantic schemas for dataset requests/responses"""
from pydantic import BaseModel, Field
from datetime import datetime
from uuid import UUID
from typing import Optional, List


class DatasetResponse(BaseModel):
    id: UUID
    filename: str
    original_filename: str
    file_size: int
    file_type: str
    rows_count: Optional[int]
    columns_count: Optional[int]
    uploaded_at: datetime
    status: str

    class Config:
        from_attributes = True


class DatasetListResponse(BaseModel):
    items: List[DatasetResponse]
    total: int
    page: int
    per_page: int


class DatasetDetailResponse(DatasetResponse):
    file_path: Optional[str]
