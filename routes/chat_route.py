from fastapi import APIRouter
from pydantic import BaseModel
from services.gemini_service import generate_ai_response

router = APIRouter()

# Request body structure
class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
def chat_with_ai(request: ChatRequest):
    
    user_message = request.message

    ai_response = generate_ai_response(user_message)

    return {
        "response": ai_response
    }