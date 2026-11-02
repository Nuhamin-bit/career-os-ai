import os
from openai import OpenAI

MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
_client = None


def get_client():
    """Create the OpenAI client only when it is first needed, so the app can start without a key."""
    global _client
    if _client is None:
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            raise RuntimeError("OPENAI_API_KEY is not set. Add it to your .env file.")
        _client = OpenAI(api_key=key)
    return _client


def ask(prompt: str) -> str:
    response = get_client().chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content


def analyze_job(job_description: str, resume: str) -> str:
    return ask(f"""
You are a senior recruiter. Evaluate this candidate honestly against the job.

JOB:
{job_description}

RESUME:
{resume}

Return:
- Hire score (0-10)
- Strengths
- Weaknesses
- Recommendation (Apply / No / Maybe)
""")


def optimize_resume(job_description: str, resume: str) -> str:
    return ask(f"""
You are an ATS resume expert. Suggest how to improve this resume for the job.
Only use experience that is already in the resume. Do not invent anything.

JOB:
{job_description}

RESUME:
{resume}

Return:
1. Missing keywords
2. ATS match score (0-100)
3. Specific rewrite suggestions
""")
