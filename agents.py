import json
import re
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-2.5-flash-lite"

CATEGORIES = [
    "Invoice",
    "Contract",
    "Resume",
    "Report",
    "Email",
    "Other"
]


def classify_document(text: str) -> str:
    prompt = f"""
Classify the following document into exactly one of these categories:

{", ".join(CATEGORIES)}

Return ONLY the category name.

Document:
{text[:3000]}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    category = response.text.strip()

    return category if category in CATEGORIES else "Other"


def extract_metadata(text: str, category: str) -> dict:

    prompt = f"""
This document has been classified as:

{category}

Extract this information as STRICT JSON.

{{
"title":"",
"date":"",
"author_or_sender":"",
"key_entities":[],
"summary":""
}}

Return ONLY JSON.

Document:

{text[:3000]}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    raw = response.text.strip()

    raw = re.sub(r"```json|```", "", raw).strip()

    try:
        return json.loads(raw)

    except Exception:

        return {
            "error": "Could not parse JSON",
            "raw_response": raw
        }