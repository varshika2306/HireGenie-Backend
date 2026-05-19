from services.gemini_service import generate_ai_response


def analyze_resume(resume_text):

    prompt = f"""
    Analyze this resume.

    Resume:
    {resume_text}

    Give:
    - key skills
    - strengths
    - weaknesses
    - missing skills
    - placement recommendations
    - ATS improvement suggestions
    """

    response = generate_ai_response(prompt)

    return response