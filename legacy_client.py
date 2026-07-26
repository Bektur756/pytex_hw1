import httpx
import asyncio


def get_user_todos_sync(user_id: int) -> dict:
    response = httpx.get(f"https://dummyjson.com/todos/user/{user_id}?delay=4000")
    return response.json()


async def get_user_data(user_id: int) -> dict:
    response = await httpx.AsyncClient().get(f"https://dummyjson.com/users/{user_id}")
    return response.json()


async def build_report(user_id: int, job_id: str, jobs: dict) -> None:
    user_data = await get_user_data(user_id)
    user_todos_data = await asyncio.to_thread(get_user_todos_sync, user_id)

    job_report = jobs.get(job_id)
    if job_report is None:
        jobs[job_id] = {"job_id": job_id, "status": "error", "result": None}
        return

    job_report.update({"status": "completed"})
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
