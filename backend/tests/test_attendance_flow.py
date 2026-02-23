from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_checkin_success():
    response = client.post(
        "/api/v1/attendance/check-in",
        json={
            "employee_id": "emp-001",
            "worksite_id": "site-hq",
            "latitude": 25.2048,
            "longitude": 55.2708,
            "claimed_template_hash": "hash_emp_001",
            "liveness_token": "live-token",
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["event_type"] == "check_in"
    assert body["proof_hash"]


def test_checkin_outside_geofence_rejected():
    response = client.post(
        "/api/v1/attendance/check-in",
        json={
            "employee_id": "emp-001",
            "worksite_id": "site-hq",
            "latitude": 26.0,
            "longitude": 56.0,
            "claimed_template_hash": "hash_emp_001",
            "liveness_token": "live-token",
        },
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "outside_geofence"
