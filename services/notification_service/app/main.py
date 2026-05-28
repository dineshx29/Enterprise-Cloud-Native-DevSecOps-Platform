from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Notification Service", version="0.1.0")


class NotificationJob(BaseModel):
    email: str
    message: str


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/notifications")
def enqueue_notification(job: NotificationJob) -> dict[str, str]:
    return {
        "status": "queued",
        "target": job.email,
        "message": job.message,
    }


@app.post("/tasks/process")
def process_queue() -> dict[str, str]:
    return {"status": "processed", "mode": "celery-compatible-stub"}
