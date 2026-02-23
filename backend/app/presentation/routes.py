from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.application.use_cases import AttendanceUseCase
from app.domain.entities import AttendanceType
from app.presentation.schemas import AttendanceRequest, AttendanceResponse, OfflineSyncRequest


def build_router(use_case: AttendanceUseCase) -> APIRouter:
    router = APIRouter(prefix="/api/v1/attendance", tags=["attendance"])

    @router.post("/check-in", response_model=AttendanceResponse)
    def check_in(payload: AttendanceRequest) -> AttendanceResponse:
        try:
            event = use_case.register_event(
                employee_id=payload.employee_id,
                worksite_id=payload.worksite_id,
                event_type=AttendanceType.CHECK_IN,
                latitude=payload.latitude,
                longitude=payload.longitude,
                claimed_template_hash=payload.claimed_template_hash,
                liveness_token=payload.liveness_token,
                occurred_at=payload.occurred_at,
            )
            return AttendanceResponse(**event.__dict__)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @router.post("/check-out", response_model=AttendanceResponse)
    def check_out(payload: AttendanceRequest) -> AttendanceResponse:
        try:
            event = use_case.register_event(
                employee_id=payload.employee_id,
                worksite_id=payload.worksite_id,
                event_type=AttendanceType.CHECK_OUT,
                latitude=payload.latitude,
                longitude=payload.longitude,
                claimed_template_hash=payload.claimed_template_hash,
                liveness_token=payload.liveness_token,
                occurred_at=payload.occurred_at,
            )
            return AttendanceResponse(**event.__dict__)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @router.post("/offline-sync", response_model=list[AttendanceResponse])
    def offline_sync(payload: OfflineSyncRequest) -> list[AttendanceResponse]:
        output: list[AttendanceResponse] = []
        for request_item in payload.events:
            try:
                event = use_case.register_event(
                    employee_id=request_item.employee_id,
                    worksite_id=request_item.worksite_id,
                    event_type=AttendanceType.CHECK_IN,
                    latitude=request_item.latitude,
                    longitude=request_item.longitude,
                    claimed_template_hash=request_item.claimed_template_hash,
                    liveness_token=request_item.liveness_token,
                    occurred_at=request_item.occurred_at,
                )
                output.append(AttendanceResponse(**event.__dict__))
            except ValueError:
                continue
        return output

    return router
