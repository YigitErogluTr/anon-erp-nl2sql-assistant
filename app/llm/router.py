from app.core.config import settings
from app.llm.providers.openai_provider import OpenAIProvider
from app.llm.providers.gemini_provider import GeminiProvider

class LLMRouter:
    def __init__(self, provider: str):
        self.provider_name = provider.lower()
        if self.provider_name == "openai":
            self.provider = OpenAIProvider(api_key=settings.OPENAI_API_KEY, model=settings.OPENAI_MODEL)
        elif self.provider_name == "gemini":
            self.provider = GeminiProvider(api_key=settings.GEMINI_API_KEY, model=settings.GEMINI_MODEL)
        else:
            raise ValueError("Unsupported provider: " + provider)

    def generate_sql(self, question: str, schema: dict, user: str, role: str, company: str):
        return self.provider.generate_sql(question=question, schema=schema, user=user, role=role, company=company)
