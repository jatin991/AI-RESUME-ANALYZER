import os
import time

from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Please add it to your .env file."
    )

client = genai.Client(api_key=API_KEY)


def analyze_resume(resume_text, job_description):

    prompt = f"""
You are an expert AI recruitment assistant.

Analyze the following resume against the job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

Provide the analysis in exactly these sections:

## Matching Skills
List the technical and professional skills from the resume
that match the job description.

## Missing Skills
List important skills mentioned in the job description
that are missing or weak in the resume.

## Resume Strengths
Give 3-5 important strengths of this resume.

## Resume Improvements
Give 5 specific and actionable improvements.

## Recommended Learning
Suggest the most important technologies or skills
the candidate should learn.

## Interview Questions
Generate 5 technical interview questions based on
the job description and the candidate's resume.

Keep the response practical and concise.
"""

    # Retry temporary Gemini 503 errors
    for attempt in range(3):

        try:

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            return response.text

        except Exception as e:

            error_message = str(e)

            if "503" in error_message or "UNAVAILABLE" in error_message:

                if attempt < 2:
                    time.sleep(3 * (attempt + 1))
                    continue

            raise e
        