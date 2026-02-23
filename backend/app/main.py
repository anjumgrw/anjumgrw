from __future__ import annotations

from fastapi import FastAPI

from app.application.use_cases import AttendanceUseCase
from app.domain.entities import Employee, Worksite
from app.infrastructure.repositories import (
    InMemoryAttendanceRepository,
    InMemoryAuditRepository,
    InMemoryEmployeeRepository,
    InMemoryWorksiteRepository,
)
from app.infrastructure.security import BasicBiometricVerifier
from app.presentation.routes import build_router


app = FastAPI(title="Attendance Platform API", version="0.1.0")

employees = InMemoryEmployeeRepository(
    [
        Employee(employee_id="emp-001", full_name="Alex Worker", biometric_template_hash="hash_emp_001"),
        Employee(employee_id="emp-002", full_name="Sam Manager", biometric_template_hash="hash_emp_002"),
    ]
)
worksites = InMemoryWorksiteRepository(
    [
        Worksite(worksite_id="site-hq", name="HQ", latitude=25.2048, longitude=55.2708),
    ]
)
attendance_repo = InMemoryAttendanceRepository()
audit_repo = InMemoryAuditRepository()
biometric_verifier = BasicBiometricVerifier()

use_case = AttendanceUseCase(
    employees=employees,
    worksites=worksites,
    attendance_repo=attendance_repo,
    audit_repo=audit_repo,
    biometric_verifier=biometric_verifier,
)

app.include_router(build_router(use_case))


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
