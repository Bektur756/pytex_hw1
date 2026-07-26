from pydantic import BaseModel


class CreateReport(BaseModel):
    user_id: int


class GetReport(BaseModel):
    job_id: int
    status: str


