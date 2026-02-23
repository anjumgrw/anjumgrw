from __future__ import annotations

from datetime import datetime, timezone
from uuid import uuid4

from app.application.services import create_proof_hash, haversine_meters
from app.core.config import settings
from app.domain.entities import AttendanceEvent, AttendanceType, AuditLogEvent
from app.domain.interfaces import (
    AttendanceRepository,
    AuditLogRepository,
    BiometricVerifier,
    EmployeeRepository,
    WorksiteRepository,
)


class AttendanceUseCase:
    def __init__(
        self,
        employees: EmployeeRepository,
        worksites: WorksiteRepository,
        attendance_repo: AttendanceRepository,
        audit_repo: AuditLogRepository,
        biometric_verifier: BiometricVerifier,
    ) -> None:
        self.employees = employees
        self.worksites = worksites
        self.attendance_repo = attendance_repo
        self.audit_repo = audit_repo
        self.biometric_verifier = biometric_verifier

    def register_event(
        self,
        employee_id: str,
        worksite_id: str,
        event_type: AttendanceType,
        latitude: float,
        longitude: float,
        claimed_template_hash: str,
        liveness_token: str,
        occurred_at: datetime | None = None,
    ) -> AttendanceEvent:
        employee = self.employees.get_by_id(employee_id)
        if employee is None:
            raise ValueError("employee_not_found")

        worksite = self.worksites.get_by_id(worksite_id)
        if worksite is None:
            raise ValueError("worksite_not_found")

        is_valid_biometric = self.biometric_verifier.verify(
            claimed_template_hash=claimed_template_hash,
            stored_template_hash=employee.biometric_template_hash,
            liveness_token=liveness_token,
        )
        if not is_valid_biometric:
            raise ValueError("biometric_verification_failed")

        distance = haversine_meters(latitude, longitude, worksite.latitude, worksite.longitude)
        if distance > settings.geofence_radius_meters:
            raise ValueError("outside_geofence")

        previous = self.audit_repo.last()
        previous_hash = previous.hash if previous else "GENESIS"
        now = occurred_at or datetime.now(timezone.utc)
        raw_payload = (
            f"{employee_id}|{worksite_id}|{event_type.value}|"
            f"{now.isoformat()}|{latitude}|{longitude}"
        )
        proof_hash = create_proof_hash(payload=raw_payload, previous_hash=previous_hash)

        event = AttendanceEvent(
            event_id=str(uuid4()),
            employee_id=employee_id,
            worksite_id=worksite_id,
            event_type=event_type,
            occurred_at=now,
            latitude=latitude,
            longitude=longitude,
            proof_hash=proof_hash,
        )
        self.attendance_repo.save(event)

        audit_item = AuditLogEvent(
            sequence=(previous.sequence + 1) if previous else 1,
            event_id=event.event_id,
            recorded_at=datetime.now(timezone.utc),
            hash=proof_hash,
            previous_hash=previous_hash,
        )
        self.audit_repo.append(audit_item)

        return event

    def register_batch(self, payloads: list[dict]) -> list[AttendanceEvent]:
        results: list[AttendanceEvent] = []
        for item in payloads:
            event = self.register_event(**item)
            results.append(event)
        return results
