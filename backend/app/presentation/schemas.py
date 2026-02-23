from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field

from app.domain.entities import AttendanceType


class AttendanceRequest(BaseModel):
    employee_id: str
    worksite_id: str
    latitude: float
    longitude: float
    claimed_template_hash: str
    liveness_token: str
    occurred_at: datetime | None = None


class AttendanceResponse(BaseModel):
    event_id: str
    employee_id: str
    worksite_id: str
    event_type: AttendanceType
    occurred_at: datetime
    proof_hash: str


class OfflineSyncRequest(BaseModel):
    events: list[AttendanceRequest] = Field(default_factory=list)
