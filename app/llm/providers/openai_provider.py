import requests
from app.llm.prompt import build_prompt

class OpenAIProvider:
    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model

    def generate_sql(self, question: str, schema: dict, user: str, role: str, company: str):
        if not self.api_key:
            raise RuntimeError("OPENAI_API_KEY is empty")

        prompt = build_prompt(question, schema, user, role, company)

        # OpenAI Responses API style payload (generic; adjust if you use official SDK)
        url = "https://api.openai.com/v1/responses"
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        payload = {
            "model": self.model,
            "input": prompt,
            "temperature": 0.0
        }
        r = requests.post(url, headers=headers, json=payload, timeout=60)
        r.raise_for_status()
        data = r.json()

        # Best-effort text extraction
        sql = ""
        if "output" in data:
            # responses API: output -> content
            for item in data["output"]:
                if item.get("type") == "message":
                    for c in item.get("content", []):
                        if c.get("type") in ("output_text", "text"):
                            sql += c.get("text", "")
        if not sql and "text" in data:
            sql = data["text"]
        sql = sql.strip()

        return sql, {"provider": "openai", "model": self.model}
