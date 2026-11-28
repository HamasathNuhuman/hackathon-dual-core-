# SmartCare AI — Intelligent Hospital Queue Optimization & Clinical Flow Platform

**Tagline:** *Less Waiting. Smarter Care. Calmer Visits.*  

SmartCare AI combines a production-ready **FastAPI + SQLite + Scikit-learn Random Forest ML + WebSocket** backend with a warm, calming **Walnut & Cream** healthcare UI/UX, privacy-safe lobby TV board, clinician consultation rooms board, and real-time patient & hospital operations workflows.

---

## Key Capabilities

### 1. Public Hospital Home & Live Waiting Room Board (`/`, `/waiting-board`)
- **Live Hospital Home (`/`):** Real-time ML average wait overlay, live department cards with Random Forest wait estimates and doctor availability, hospital-wide flow stats, overcrowding advisory banner, and quick self check-in workflow.
- **Privacy-Safe Waiting Room TV Board (`/waiting-board`):** Displays only queue token numbers (`GM-003`), Now Serving room calls, live department ML wait times, and upcoming queue tokens with zero patient PII — synchronized live via WebSockets (`/ws/queue`) and `/api/queue/public-board`.

### 2. Patient Portal (`/patient`)
- **Dashboard Overview:** Active ticket number, clinic department, currently serving number, queue position, Random Forest ML estimated wait time, ML transparency factors, and department load bars.
- **Check-In & Join Queue:** Sequential FCFS queue registration with timestamp preservation, duplicate active registration prevention, live department preview, and instant confirmation ticket.
- **Live Queue Tracker:** Visual 4-step visit journey (`Checked In → Approaching → In Room → Completed`), real-time WebSocket updates, transparent ML prediction factors, and cancel queue action.
- **Notifications & Visit History:** Real-time alerts (joined, approaching, called, wait shifts) and full visit history comparing estimated vs. actual wait times.

### 3. Hospital Admin Command Center (`/admin`)
- **Operations Overview:** 6 live KPI cards, department load & capacity progress bars, overcrowding alert banner, and quick **Call Next** department monitor cards.
- **Patient Queue Desk:** Department pill filters, search, status filters, **Call Next**, **Mark Completed**, **Mark Absent**, **Cancel Queue**, **Staff-Authorized Emergency Priority Override**, and **Patient Details Modal**.
- **Doctor Rooms Board:** Card-based live clinician room view to call the next patient, complete active visits, or toggle doctor availability in one click.
- **Departments & Doctors CRUD:** Full management of departments (capacity, average consultation duration, overcrowding wait threshold) and doctors (department assignment, live availability status with instant ML wait recalculation).
- **ML Predictions & Overcrowding Alerts:** Trained `RandomForestRegressor` waiting-time simulator, hourly patient volume forecaster, model accuracy metrics (`R²`, `MAE`), and real-time congestion alerts.
- **Smart Patient Flow Optimizer:** Bottleneck detection vs. available capacity clinics with human-in-the-loop clinical governance safeguards.
- **Analytics & Reports:** 7 interactive Recharts visualizations covering registration trends, department waits, distribution, throughput, hourly volume forecasts, predicted vs. actual waits, and congestion index trends.

---

## Demo Accounts

Pre-seeded automatically on backend startup (and available via 1-click auto-fill on `/login`):

| Role | Email | Password |
| :--- | :--- | :--- |
| **Patient** | `patient@smartcare.ai` | `patient123` |
| **Hospital Admin** | `admin@smartcare.ai` | `admin123` |

---

## Quick Start

### Option 1: One-Click Windows Launcher
```powershell
.\start.ps1
```

### Option 2: Manual Start
1. **Backend (FastAPI + SQLite + Scikit-learn):**
   ```powershell
   cd backend
   .\.venv\Scripts\uvicorn.exe main:app --reload --host 127.0.0.1 --port 8000
   ```
   - API: `http://127.0.0.1:8000`
   - Swagger Docs: `http://127.0.0.1:8000/docs`

2. **Frontend (React + Vite + Tailwind CSS):**
   ```powershell
   cd frontend
   npm run dev -- --host 127.0.0.1 --port 5173
   ```
   - App: `http://127.0.0.1:5173`
