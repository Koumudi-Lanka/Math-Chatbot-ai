import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api-inference.huggingface.co/models/google/flan-t5-base"

headers = {
    "Authorization": f"Bearer {os.getenv('HF_API_KEY')}"
}

def explain_math(question):
    prompt = f"Explain this math problem step by step: {question}"
    
    try:
        response = requests.post(
            API_URL,
            headers=headers,
            json={"inputs": prompt}
        )
        result = response.json()
        return result[0]["generated_text"]
    except Exception as e:
        return f"Explanation unavailable: {e}"