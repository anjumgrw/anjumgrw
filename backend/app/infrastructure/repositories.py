from __future__ import annotations

from collections.abc import Iterable

from app.domain.entities import AttendanceEvent, AuditLogEvent, Employee, Worksite
from app.domain.interfaces import (
    AttendanceRepository,
    AuditLogRepository,
    EmployeeRepository,
    WorksiteRepository,
)


class InMemoryEmployeeRepository(EmployeeRepository):
    def __init__(self, seed: list[Employee]) -> None:
        self._data = {x.employee_id: x for x in seed}

    def get_by_id(self, employee_id: str) -> Employee | None:
        return self._data.get(employee_id)


class InMemoryWorksiteRepository(WorksiteRepository):
    def __init__(self, seed: list[Worksite]) -> None:
        self._data = {x.worksite_id: x for x in seed}

    def get_by_id(self, worksite_id: str) -> Worksite | None:
        return self._data.get(worksite_id)


class InMemoryAttendanceRepository(AttendanceRepository):
    def __init__(self) -> None:
        self._events: list[AttendanceEvent] = []

    def save(self, event: AttendanceEvent) -> None:
        self._events.append(event)

    def list_by_employee(self, employee_id: str) -> Iterable[AttendanceEvent]:
        return [e for e in self._events if e.employee_id == employee_id]


class InMemoryAuditRepository(AuditLogRepository):
    def __init__(self) -> None:
        self._items: list[AuditLogEvent] = []

    def append(self, item: AuditLogEvent) -> None:
        self._items.append(item)

    def last(self) -> AuditLogEvent | None:
        if not self._items:
            return None
        return self._items[-1]
