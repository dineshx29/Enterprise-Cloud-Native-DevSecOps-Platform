from datetime import datetime, timezone

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Analytics Service", version="0.1.0")


class MetricPoint(BaseModel):
    name: str
    value: float
    unit: str = "count"


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/metrics", response_model=list[MetricPoint])
def metrics() -> list[MetricPoint]:
    return [
        MetricPoint(name="request_count", value=1842),
        MetricPoint(name="error_rate", value=0.27, unit="percent"),
        MetricPoint(name="latency_p95_ms", value=182, unit="ms"),
    ]


@app.get("/reports")
def reports() -> dict[str, object]:
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "formats": ["json", "csv"],
        "summary": {"active_users": 8421, "deployments": 184},
    }
