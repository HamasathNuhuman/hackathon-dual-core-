from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database.session import Base, engine, SessionLocal
from app.database.seed import seed_database
from app.ml.predictor import ml_predictor
from app.routes import auth, departments, doctors, queue, notifications, ml, analytics
from app.services.websocket_manager import ws_manager


@asynccontextmanager
async def lifespan(_: FastAPI):
    # Initialize SQLite schema, ensure ML models are trained/loaded, and seed demo data
    Base.metadata.create_all(bind=engine)
    ml_predictor.ensure_loaded()
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="SmartCare AI API",
    description="Intelligent Hospital Queue Optimization & Waiting Time Prediction System",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(departments.router)
app.include_router(doctors.router)
app.include_router(queue.router)
app.include_router(notifications.router)
app.include_router(ml.router)
app.include_router(analytics.router)


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "ml_models_loaded": True,
    }


@app.websocket("/ws/queue")
async def websocket_queue_updates(websocket: WebSocket):
    await ws_manager.connect(websocket)
    try:
        while True:
            # Keep connection alive; ignore client pings/messages
            await websocket.receive_text()
    except WebSocketDisconnect:
        ws_manager.disconnect(websocket)
    except Exception:
        ws_manager.disconnect(websocket)
