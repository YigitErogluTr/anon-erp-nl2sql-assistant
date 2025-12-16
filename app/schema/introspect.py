import json, os
from sqlalchemy import create_engine, text
from app.core.config import settings

def _build_dsn() -> str:
    if settings.DB_DSN:
        return settings.DB_DSN
    # fallback: user provides full DSN in DB_DSN (recommended). Keep generic here.
    raise RuntimeError("DB_DSN is required in this anonymized template.")

def load_allowlist() -> set[str]:
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "policies", "allowlist.json")
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return set(data.get("tables", []))

def introspect_schema() -> dict:
    """Return {tables: {table: [col1,col2,...]}} limited by allowlist."""
    dsn = _build_dsn()
    engine = create_engine(dsn, pool_pre_ping=True)
    allow = load_allowlist()

    tables: dict[str, list[str]] = {}

    with engine.connect() as conn:
        if settings.DB_DIALECT == "mssql":
            q = text("""
                SELECT TABLE_SCHEMA, TABLE_NAME, COLUMN_NAME
                FROM INFORMATION_SCHEMA.COLUMNS
                ORDER BY TABLE_SCHEMA, TABLE_NAME, ORDINAL_POSITION
            """)
        else:
            q = text("""
                SELECT table_schema AS TABLE_SCHEMA, table_name AS TABLE_NAME, column_name AS COLUMN_NAME
                FROM information_schema.columns
                ORDER BY table_schema, table_name, ordinal_position
            """)

        rows = conn.execute(q).fetchall()
        for schema, table, col in rows:
            full = f"{schema}.{table}" if schema else table
            if allow and full not in allow and table not in allow:
                continue
            tables.setdefault(full, []).append(col)

    return {"tables": tables}
