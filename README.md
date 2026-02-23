# Attendance Platform Starter (Clean Architecture)

This repository is a **step-by-step starter** for building a 2026-ready attendance application with:

- Geofenced check-in/check-out
- Biometric verification hooks (with liveness integration point)
- Offline sync ingestion
- Immutable proof-of-presence logs
- Privacy-first data handling

## 1) Chosen Path

To keep the architecture maintainable and scalable, this starter uses:

- **Backend**: FastAPI (Python)
- **Architecture**: Clean Architecture style (Presentation → Application → Domain → Infrastructure)
- **Persistence (starter mode)**: In-memory repositories (easy to run now), with clear interfaces to swap to PostgreSQL/Redis.

## 2) Repository Structure

```text
backend/
  app/
    main.py
    core/
      config.py
    domain/
      entities.py
      interfaces.py
    application/
      services.py
      use_cases.py
    infrastructure/
      repositories.py
      security.py
    presentation/
      schemas.py
      routes.py
  tests/
    test_attendance_flow.py
```

## 3) Step-by-Step Build Plan

1. **Core domain model**
   - Employee, worksite, attendance event, immutable audit event.
2. **Business rules**
   - Geofence validation, biometric verification abstraction, proof-chain logging.
3. **API layer**
   - `POST /api/v1/attendance/check-in`
   - `POST /api/v1/attendance/check-out`
   - `POST /api/v1/attendance/offline-sync`
4. **Security and privacy baseline**
   - Store biometric templates as hashes only.
   - Keep location only for event windows (check in/out payload).
5. **Production hardening (next iteration)**
   - Swap repository adapters to PostgreSQL + Redis.
   - Integrate real liveness detection provider.
   - Add JWT (Auth0/Firebase) middleware.

## 4) Run

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
uvicorn app.main:app --reload --port 8000
```

## 5) Test

```bash
cd backend
pytest -q
```

## 6) Next Recommended Milestones

- Add PostgreSQL implementation for repositories.
- Add Redis presence cache.
- Add background worker for payroll-ready daily summaries.
- Add mobile client skeleton (Flutter/React Native) consuming these APIs.
