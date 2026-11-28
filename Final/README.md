Team name        : DualCore

Member names      :MNF.Hamasath , N.Dharsha

GitHub usernames  : HamasathNuhuman, shadharu814(Dharsha Namasivayam)

Selected Problem Statement
ID & Track 04 | PS-05 | Healthcare :- Reducing Hospital Waiting Times

Project Title
SmartCareAI – Intelligent Hospital Queue and Patient Flow Management System

Problem Statement


Hospitals often experience long patient waiting times due to inefficient queue management, uneven distribution of patients among doctors, and difficulties in identifying department congestion. Patients may wait longer when queues are not properly organized according to urgency, doctor availability, and workload. The lack of accurate waiting-time information and real-time visibility into patient flow can also make it difficult for hospital staff to manage resources efficiently and provide patients with a clear understanding of their waiting progress.

Proposed Solution


SmartCareAI is an intelligent hospital queue and patient flow management system designed to address these challenges by improving how patients are registered, prioritized, assigned, and monitored throughout their hospital visit. The system generates queue numbers during patient registration and supports staff-assisted triage, allowing authorized staff to assign patient urgency and manage queues according to priority and arrival time. By monitoring doctor availability and workload, CareFlow supports more balanced patient allocation among eligible doctors. It also uses machine learning to estimate patient waiting times based on queue conditions and other relevant factors, while monitoring department congestion through queue and workload information. Patients can track their queue status and estimated waiting time, while hospital staff can use the dashboard to monitor patient flow, identify delays, and make informed operational decisions. Together, these functionalities help improve queue organization, provide better visibility into waiting times, and support more efficient use of hospital resources, contributing to the goal of reducing avoidable hospital waiting times.


Public GitHub repository link  :https://github.com/HamasathNuhuman/hackathon-dual-core-.git


Final GitHub commit ID         :84b1db9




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
