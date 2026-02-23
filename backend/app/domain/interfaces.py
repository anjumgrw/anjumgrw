from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Iterable

from app.domain.entities import AttendanceEvent, AuditLogEvent, Employee, Worksite


class EmployeeRepository(ABC):
    @abstractmethod
    def get_by_id(self, employee_id: str) -> Employee | None:
        raise NotImplementedError


class WorksiteRepository(ABC):
    @abstractmethod
    def get_by_id(self, worksite_id: str) -> Worksite | None:
        raise NotImplementedError


class AttendanceRepository(ABC):
    @abstractmethod
    def save(self, event: AttendanceEvent) -> None:
        raise NotImplementedError

    @abstractmethod
    def list_by_employee(self, employee_id: str) -> Iterable[AttendanceEvent]:
        raise NotImplementedError


class AuditLogRepository(ABC):
    @abstractmethod
    def append(self, item: AuditLogEvent) -> None:
        raise NotImplementedError

    @abstractmethod
    def last(self) -> AuditLogEvent | None:
        raise NotImplementedError


class BiometricVerifier(ABC):
    @abstractmethod
    def verify(self, claimed_template_hash: str, stored_template_hash: str, liveness_token: str) -> bool:
        raise NotImplementedError
