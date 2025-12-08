import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generate_plan(goal: str):
    prompt = f"""
    Break down the following goal into actionable tasks with:
    - task name
    - estimated duration in days
    - dependencies

    Return JSON only.

    Goal: "{goal}"
    """

    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(prompt)

    return response.text
