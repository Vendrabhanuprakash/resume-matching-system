import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def load_default_analysis():

    try:

        with open(
            "default_analysis.json",
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    except Exception as e:

        print("Could not load default analysis:", e)

        return {
            "score": 0,
            "matching_skills": [],
            "missing_skills": [],
            "relevant_experience": [],
            "explanation": "AI analysis is currently unavailable."
        }
def match_resume(resume_text, job_description):

    try:
        prompt = f"""
You are an expert technical recruiter.

Compare the candidate's resume with the job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

Analyze the candidate based only on the information provided.

Return ONLY valid JSON.
Do not use markdown.
Do not use ```json.
Do not add any explanation outside the JSON.

Use exactly this structure:

{{
    "score": 85,
    "matching_skills": [
        "Python",
        "Django"
    ],
    "missing_skills": [
        "Docker"
    ],
    "relevant_experience": [
        "Built Django web applications",
        "Worked with SQL databases"
    ],
    "explanation": "Short explanation of the overall match."
}}

Rules:
- Do not assume a requirement is optional or preferred unless the job description explicitly says it is optional, preferred, or a plus.
- Do not change the importance of any job requirement.
- If a required skill is missing from the resume, include it in missing_skills.
- score must be an integer from 0 to 100.
- matching_skills must contain skills found in both the resume and job description.
- missing_skills must contain important job requirements not clearly present in the resume.
- relevant_experience must contain short points from the resume relevant to the job.
- explanation must be short and clear.
"""
    
        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=prompt
        )
    
        return json.loads(response.text)
    except Exception as e:

        print("Gemini unavailable:", e)
        print("Using default analysis.")

        return load_default_analysis()
    