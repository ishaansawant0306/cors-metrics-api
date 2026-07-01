import time
import uuid

from fastapi import FastAPI, Query, Request
from fastapi.middleware.cors import CORSMiddleware

EMAIL = "24f2007256@ds.study.iitm.ac.in"
ALLOWED_ORIGIN = "https://dash-klig5l.example.com"

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[ALLOWED_ORIGIN],
    allow_credentials=True,
    allow_methods=["GET", "OPTIONS"],
    allow_headers=["*"],
)


@app.middleware("http")
async def add_tracing_headers(request: Request, call_next):
    start = time.perf_counter()
    request_id = str(uuid.uuid4())

    response = await call_next(request)

    duration = time.perf_counter() - start
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Process-Time"] = f"{duration:.6f}"
    return response


@app.get("/stats")
async def stats(values: str = Query(..., description="Comma-separated integers")):
    nums = [int(part.strip()) for part in values.split(",") if part.strip() != ""]

    count = len(nums)
    total = sum(nums)
    mn = min(nums)
    mx = max(nums)
    mean = total / count

    return {
        "email": EMAIL,
        "count": count,
        "sum": total,
        "min": mn,
        "max": mx,
        "mean": mean,
    }


@app.get("/")
async def root():
    return {"status": "ok", "service": "cors-aware-metrics-api"}
