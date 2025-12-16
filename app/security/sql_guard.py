import re

DISALLOWED = re.compile(r"\b(insert|update|delete|merge|drop|alter|truncate|create|grant|revoke|exec|execute)\b", re.I)
MULTI_STMT = re.compile(r";\s*\S")

def _has_limit(sql: str, dialect: str) -> bool:
    s = sql.lower()
    if dialect == "mssql":
        return (" top " in s) or (" fetch next " in s) or (" offset " in s)
    return (" limit " in s) or (" fetch first " in s)

def guard_sql(sql: str, max_rows: int = 200, force_limit: bool = True, dialect: str = "mssql"):
    warnings = []
    s = sql.strip()

    if not s.lower().startswith("select"):
        return False, ["Only SELECT is allowed"]

    if DISALLOWED.search(s):
        return False, ["Disallowed keyword detected"]

    if MULTI_STMT.search(s):
        return False, ["Multiple statements are not allowed"]

    # Optionally enforce limit/top
    if force_limit and not _has_limit(s, dialect):
        warnings.append(f"No LIMIT/TOP detected. Consider limiting results to <= {max_rows} rows.")

    return True, warnings
