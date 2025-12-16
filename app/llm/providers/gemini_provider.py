import requests
from app.llm.prompt import build_prompt

class GeminiProvider:
    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model

    def generate_sql(self, question: str, schema: dict, user: str, role: str, company: str):
        if not self.api_key:
            raise RuntimeError("GEMINI_API_KEY is empty")

        prompt = build_prompt(question, schema, user, role, company)

        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent?key={self.api_key}"
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0.0}
        }
        r = requests.post(url, json=payload, timeout=60)
        r.raise_for_status()
        data = r.json()

        sql = ""
        # candidates[0].content.parts[].text
        for cand in data.get("candidates", [])[:1]:
            content = cand.get("content", {})
            for part in content.get("parts", []):
                if "text" in part:
                    sql += part["text"]
        sql = sql.strip()

        return sql, {"provider": "gemini", "model": self.model}
