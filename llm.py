from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()
client = genai.Client()

MODELS = ["gemini-3.1-flash-lite", "gemini-3.8-flash"]

def ask(prompt, schema):
    for model in MODELS:
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config={"response_mime_type": "application/json",
                        "response_schema": schema},
            )
            return response.parsed
        except errors.APIError as e:
            if e.code not in (404, 429, 500, 503):
                raise
            print(model, "not available:", e.code)
    raise RuntimeError("All models are busy. Try again later.")
