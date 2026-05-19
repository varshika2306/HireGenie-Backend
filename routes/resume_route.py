from fastapi import APIRouter, UploadFile, File
import shutil

from utils.pdf_parser import extract_text_from_pdf
from agents.resume_agent import analyze_resume

router = APIRouter()


@router.post("/analyze-resume")
async def analyze_uploaded_resume(file: UploadFile = File(...)):

    # Save uploaded file temporarily
    temp_file_path = f"temp_{file.filename}"

    with open(temp_file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text
    resume_text = extract_text_from_pdf(temp_file_path)

    # Analyze using AI
    result = analyze_resume(resume_text)

    return {
        "analysis": result
    }