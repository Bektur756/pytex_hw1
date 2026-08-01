import asyncio
import uuid
from fastapi import FastAPI
from building_report import build_report


JOBS = {}

app = FastAPI(title="HW Week 1")


@app.get("/reports/jobs/{job_id}")
async def get_job_report(job_id: uuid.UUID):
    return JOBS.get(str(job_id))


@app.post("/reports/{user_id}")
async def create_user_report(user_id: int):
    job_id = str(uuid.uuid4())
    status = "running"
    JOBS[job_id] = {"job_id": job_id, "status": status}
    asyncio.create_task(build_report(user_id, job_id, JOBS))
    return {"job_id": job_id, "status": status}


@app.get("/ping")
async def ping():
    return {"message": "pong"}
