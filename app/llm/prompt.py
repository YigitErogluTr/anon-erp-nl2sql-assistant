def build_prompt(question: str, schema: dict, user: str, role: str, company: str) -> str:
    # Schema is passed as a compact text to avoid token bloat
    lines = []
    lines.append("You are an assistant that converts natural language to SQL.")
    lines.append("Rules:")
    lines.append("- Output ONLY SQL (no markdown, no explanation).")
    lines.append("- SELECT-only. No INSERT/UPDATE/DELETE/DDL.")
    lines.append("- Use only tables/columns that exist in the schema.")
    lines.append("- Prefer explicit column names; avoid SELECT * unless necessary.")
    lines.append("- Apply a row limit/top when possible.")
    lines.append("")
    lines.append(f"Context: user={user}, role={role}, company={company}")
    lines.append("")
    lines.append("Schema (tables -> columns):")
    for t, cols in schema.get("tables", {}).items():
        lines.append(f"- {t}: " + ", ".join(cols))
    lines.append("")
    lines.append("Question:")
    lines.append(question.strip())
    return "\n".join(lines)
