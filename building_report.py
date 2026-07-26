import httpx
import asyncio
from legacy_client import get_user_todos_sync


async def get_user_data(user_id: int) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.get(f"https://dummyjson.com/users/{user_id}")
        response.raise_for_status()
    return response.json()


async def build_report(user_id: int, job_id: str, jobs: dict) -> None:
    try:
        async with asyncio.TaskGroup() as tg:
            user_task = tg.create_task(get_user_data(user_id))
            user_todos_task = tg.create_task(asyncio.to_thread(get_user_todos_sync, user_id))
        user_data = user_task.result()
        user_todos_data = user_todos_task.result()

    except Exception as e:
        jobs[job_id] = {
            "job_id": job_id,
            "status": "error",
            "error": str(e),
            "result": None,
        }
        return

    job_report = jobs.get(job_id)
    if job_report is None:
        jobs[job_id] = {"job_id": job_id, "status": "error", "result": None}
        return

    job_report.update({"status": "done"})
    job_report["result"] = {
        "user": {
            "user_id": user_id,
            "user_name": user_data["username"],
            "email": user_data["email"]
        },
        "todos": {
            "total": user_todos_data["total"],
            "completed": sum(
                1 for todo in user_todos_data["todos"] if todo["completed"]
            ),
            "items": [
                {
                    "id": todo["id"],
                    "todo": todo["todo"],
                    "completed": todo["completed"],
                }
                for todo in user_todos_data["todos"]
            ],
        }
    }
