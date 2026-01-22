# import os
# import requests

# HF_TOKEN = os.getenv("HF_API_TOKEN")
# MODEL = "google/flan-t5-base"

# def call_llm(prompt):
#     if not HF_TOKEN:
#         return "HF_API_TOKEN not set"

#     url = f"https://router.huggingface.co/hf-inference/models/{MODEL}"

#     headers = {
#         "Authorization": f"Bearer {HF_TOKEN}",
#         "Content-Type": "application/json",
#         "Accept": "application/json"
#     }

#     payload = {
#         "inputs": prompt
#     }

#     response = requests.post(url, headers=headers, json=payload, timeout=90)

#     # ---- Defensive handling ----
#     if response.status_code != 200:
#         return f"HTTP {response.status_code}: {response.text}"

#     if not response.text.strip():
#         return "Empty response (model loading or busy)"

#     try:
#         data = response.json()
#     except Exception as e:
#         return f"JSON parse error: {e} | Raw: {response.text}"

#     if isinstance(data, dict) and "error" in data:
#         return f"HF error: {data}"

#     return data[0]["generated_text"]



# from openai import OpenAI

# client = OpenAI()

# def call_llm(prompt):
#     response = client.chat.completions.create(
#         model="gpt-3.5-turbo",
#         messages=[{"role": "user", "content": prompt}],
#         temperature=0
#     )
#     return response.choices[0].message.content

# Using Google Gemini API
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def call_llm(prompt):
    model = genai.GenerativeModel("gemini-2.5-flash-lite")
    response = model.generate_content(prompt)
    return response.text
