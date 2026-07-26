import uuid

import httpx
import asyncio
import pprint


def get_user_todos_sync(user_id: int) -> dict:
    response = httpx.get(f"https://dummyjson.com/todos/user/{user_id}?delay=4000")
    return response.json()


async def get_user_data(user_id: int) -> dict:
    response = httpx.AsyncClient().get(f"https://dummyjson.com/users/{user_id}")
    return response.json()


async def build_report(user_id: int, job_id: uuid.UUID) -> dict:
    user_data = await get_user_data(user_id)
    user_todos_data = await asyncio.to_thread(get_user_todos_sync, user_id)
    pprint.pprint(user_data)
    pprint.pprint(user_todos_data)

