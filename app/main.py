from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.core.config import settings
from app.core.logging import get_logger
from app.llm.router import LLMRouter
from app.security.sql_guard import guard_sql
from app.schema.cache import SchemaCache

log = get_logger("api")
app = FastAPI(title="Anon ERP NL2SQL (OpenAI+Gemini)", version="1.0.0")

router = LLMRouter(provider=settings.PROVIDER)
schema_cache = SchemaCache()

class AskRequest(BaseModel):
    question: str = Field(..., min_length=3)
    user: str = "anonymous"
    role: str = "analyst"
    company: str = "ERP_GENERIC"

class AskResponse(BaseModel):
    sql: str
    provider: str
    model: str
    warnings: list[str] = []

@app.get("/health")
def health():
    return {"ok": True, "provider": settings.PROVIDER, "db_dialect": settings.DB_DIALECT}

@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    # 1) schema (cached)
    schema = schema_cache.get_or_load()

    # 2) prompt -> sql
    sql, meta = router.generate_sql(question=req.question, schema=schema, user=req.user, role=req.role, company=req.company)

    # 3) guard
    ok, warnings = guard_sql(sql, max_rows=settings.SQL_MAX_ROWS, force_limit=settings.FORCE_LIMIT, dialect=settings.DB_DIALECT)
    if not ok:
        raise HTTPException(status_code=400, detail={"error": "SQL rejected by policy", "sql": sql, "warnings": warnings})

    return AskResponse(sql=sql, provider=meta["provider"], model=meta["model"], warnings=warnings)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8080, reload=False)
