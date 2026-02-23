from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class AttendanceType(str, Enum):
    CHECK_IN = "check_in"
    CHECK_OUT = "check_out"


@dataclass(frozen=True)
class Employee:
    employee_id: str
    full_name: str
    biometric_template_hash: str


@dataclass(frozen=True)
class Worksite:
    worksite_id: str
    name: str
    latitude: float
    longitude: float


@dataclass(frozen=True)
class AttendanceEvent:
    event_id: str
    employee_id: str
    worksite_id: str
    event_type: AttendanceType
    occurred_at: datetime
    latitude: float
    longitude: float
    proof_hash: str


@dataclass(frozen=True)
class AuditLogEvent:
    sequence: int
    event_id: str
    recorded_at: datetime
    hash: str
    previous_hash: str
