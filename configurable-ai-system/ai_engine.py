from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key or not api_key.strip():
    raise RuntimeError("OPENROUTER_API_KEY is missing or empty. Please set it in .env.")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key.strip(),
)


def analyze_customer_message(company_config, customer_message):
    prompt = f"""
You are an AI business analyst.

Analyze the customer message based on the company configuration.

Company Configuration:
Company Name: {company_config["company_name"]}
Industry: {company_config["industry"]}
Business Goal: {company_config["business_goal"]}
Products / Services: {company_config["products"]}

Customer Message:
{customer_message}

Lead scoring rules:
- 0-30 = cold: vague message, no clear buying intent, just browsing.
- 31-70 = warm: interested but still unsure, asking general questions.
- 71-100 = hot: clear buying intent, asks for price, recommendation, availability, booking, or next step.

If the customer asks for suggestions, recommendations, pricing, availability, booking, or says they need something, score should usually be hot.

Return ONLY valid JSON with this structure:
{{
  "intent": "...",
  "sentiment": "positive | neutral | negative",
  "lead_score": 0,
  "lead_status": "cold | warm | hot",
  "recommended_action": "...",
  "suggested_reply": "..."
}}
"""
    response = client.chat.completions.create(
        model="openai/gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": "You analyze business customer messages and return structured JSON only."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
    )

    content = response.choices[0].message.content

    try:
        result = json.loads(content)

        score = result.get("lead_score", 0)

        if score >= 71:
            result["lead_status"] = "hot"
        elif score >= 31:
            result["lead_status"] = "warm"
        else:
            result["lead_status"] = "cold"

        return result
    except json.JSONDecodeError:
        return {
            "intent": "unknown",
            "sentiment": "neutral",
            "lead_score": 0,
            "lead_status": "cold",
            "recommended_action": "Could not parse AI response.",
            "suggested_reply": content
        }