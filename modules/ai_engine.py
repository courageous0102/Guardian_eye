import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_security(web, deface, apk=None):

    prompt = f"""
    Analyze the following security data:

    Web Scan: {web}
    Defacement: {deface}
    APK: {apk}

    Provide:
    - Risk Level
    - Reason
    - Possible Attack
    - Fix Suggestions
    """

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"AI Error: {e}"