import anthropic
import json
import os
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


async def analyze_interview(candidate_name, job_role, question, answer):
    """
    Sends the interview answer to Claude and gets back structured feedback.
    """

    prompt = f"""
You are an expert interview coach.

Candidate: {candidate_name}
Job Role: {job_role}
Question: {question}
Answer: {answer}

Respond ONLY with this JSON format (no extra text):
{{
    "score": <0-100 integer>,
    "strengths": ["strength1", "strength2", "strength3"],
    "weaknesses": ["weakness1", "weakness2"],
    "tips": ["tip1", "tip2", "tip3"],
    "summary": "2-3 sentence overall feedback"
}}
"""

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}]
    )

    response_text = message.content[0].text

    try:
        return json.loads(response_text)
    except json.JSONDecodeError:
        return {
            "score": 0,
            "strengths": ["Could not analyze"],
            "weaknesses": ["Analysis failed"],
            "tips": ["Please try again"],
            "summary": "Analysis error. Please try again."
        }