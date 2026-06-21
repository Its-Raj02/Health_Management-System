import os
from dotenv import load_dotenv
from groq import Groq


load_dotenv()


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def predict_health(glucose, haemoglobin, cholesterol):
    prompt = f"""
You are a medical report generator AI.

IMPORTANT RULES:
- Do NOT give emergency treatments like injection, blood transfusion, hospitalization
- Do NOT give dangerous medical advice
- Keep advice general and safe (diet, exercise, doctor consultation)

Return EXACTLY 3 lines:

Risk: <simple condition>
Reason: <short explanation based on data>
Advice: <safe general advice only>

Data:
Glucose: {glucose}
Haemoglobin: {haemoglobin}
Cholesterol: {cholesterol}
"""

 

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        return "API Error"