import os
from dotenv import load_dotenv

import google.generativeai as genai
from groq import Groq

load_dotenv()

# -----------------------------
# Gemini Setup
# -----------------------------
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

gemini_model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

# -----------------------------
# Groq Setup
# -----------------------------
groq_client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# -----------------------------
# Universal LLM Function
# -----------------------------
def generate_response(prompt):

    try:

        print("🟢 Trying Gemini...")

        response = gemini_model.generate_content(
            prompt
        )

        print("✅ Using Gemini")

        return response.text

    except Exception as e:

        print("❌ Gemini Failed")
        print(e)

        try:

            print("🚀 Switching to Groq...")

            response = groq_client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            print("✅ Using Groq")

            return response.choices[0].message.content

        except Exception as groq_error:

            print("❌ Groq Failed")
            print(groq_error)

            return f"""
⚠️ All AI providers are currently unavailable.

Gemini Error:
{e}

Groq Error:
{groq_error}
"""