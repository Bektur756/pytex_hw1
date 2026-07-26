import asyncio
import uuid
from fastapi import FastAPI

from legacy_client import build_report
from schema import CreateReport, GetReport


JOBS = {}

app = FastAPI(title="HW Week 1")


app.get("/reports/jobs/{job_id}")
async def get_job_report(body: GetReport):
    return {"job_id": body.job_id, "status": "completed"}


app.post("/reports/{user_id}")
async def create_user_report(body: CreateReport):
    job_id = uuid.uuid4()
    status = "running"
    JOBS[job_id] = {"job_id": job_id, "status": status}
    asyncio.create_task(build_report(body.user_id, job_id))
    return {"job_id": job_id, "status": status}
