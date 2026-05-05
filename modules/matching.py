import json
import re
from google import genai
from google.genai import types
import config

def match_job(candidate_features: dict, job_description: str) -> dict:
    client = genai.Client()
    
    prompt = f"""
    Evaluate the candidate's extracted features against the Job Description.
    Return ONLY valid JSON in this format:
    {{
      "score": "A decimal between 0.0 and 1.0 representing the match",
      "reasoning": "A brief 50-word note explaining the score"
    }}
    
    CANDIDATE FEATURES:
    {json.dumps(candidate_features)}
    
    JOB DESCRIPTION:
    {job_description}
    """
    
    try:
        response = client.models.generate_content(
            model=config.MODEL,
            config=types.GenerateContentConfig(temperature=0.1),
            contents=prompt,
        )
        text = re.sub(r"```(json)?", "", response.text).strip()
        result = json.loads(text)
        return {
            "score": float(result.get("score", 0.0)),
            "reasoning": result.get("reasoning", "No reasoning provided")
        }
    except Exception:
        return {"score": 0.0, "reasoning": "Scoring failed."}