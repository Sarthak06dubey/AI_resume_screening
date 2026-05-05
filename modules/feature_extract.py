import json
import re
from google import genai
from google.genai import types
import config

def extract_features(resume_text: str) -> dict:
    client = genai.Client()
    
    prompt = """
    Analyze the resume and extract the following features into valid JSON format:
    {
      "name": "Full Candidate Name",
      "email": "Email Address",
      "skills": ["skill 1", "skill 2"],
      "years_of_experience": "Number representing total years of experience",
      "qualifications": ["Degree 1", "Certification 1"]
    }
    Return ONLY the JSON.
    """
    
    try:
        response = client.models.generate_content(
            model=config.MODEL,
            config=types.GenerateContentConfig(temperature=0.1),
            contents=prompt + "\n\nRESUME TEXT:\n" + resume_text,
        )
        text = re.sub(r"```(json)?", "", response.text).strip()
        return json.loads(text)
    except Exception:
        return {
            "name": "Unknown", 
            "email": "Not found", 
            "skills": [], 
            "years_of_experience": "0", 
            "qualifications": []
        }