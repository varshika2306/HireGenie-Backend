from fastapi import APIRouter
from pydantic import BaseModel

from agents.career_agent import career_graph

router = APIRouter()


class CareerRequest(BaseModel):
    message: str


@router.post("/career-agent")
def run_career_agent(request: CareerRequest):

    result = career_graph.invoke({
        "user_input": request.message
    })

    return result