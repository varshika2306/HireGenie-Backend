from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.chat_route import router as chat_router
from routes.career_route import router as career_router
from routes.resume_route import router as resume_router

app = FastAPI()

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(chat_router)
app.include_router(career_router)
app.include_router(resume_router)

@app.get("/")
def home():
    return {"message": "HireGenie Backend Running"}