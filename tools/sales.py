"""Read-only sales queries. The caller selects a fixed template; raw SQL is never accepted."""
import os
from datetime import date
from psycopg import connect
from psycopg.rows import dict_row

QUERIES = {
    "sales_by_region": """
        SELECT region, SUM(amount) AS total_sales
        FROM sales
        WHERE sale_date >= %s AND sale_date < %s
        GROUP BY region ORDER BY total_sales DESC
    """,
    "sales_last_month": """
        SELECT region, SUM(amount) AS total_sales
        FROM sales
        WHERE sale_date >= %s AND sale_date < %s
        GROUP BY region ORDER BY total_sales DESC
    """,
}

DESCRIPTION = "Read aggregated sales from PostgreSQL using one of the approved report templates."
JSON_SCHEMA = {
    "type": "object",
    "properties": {
        "template": {"type": "string", "enum": ["sales_by_region", "sales_last_month"]},
        "start_date": {"type": "string", "format": "date"},
        "end_date": {"type": "string", "format": "date"}
    },
    "required": ["template", "start_date", "end_date"],
    "additionalProperties": False
}
RISK = "low (read-only)"

def query_sales_db(template: str, start_date: str, end_date: str, connection=None):
    if template not in QUERIES:
        raise ValueError("Unknown sales query template")
    start, end = date.fromisoformat(start_date), date.fromisoformat(end_date)
    if start >= end:
        raise ValueError("start_date must be earlier than end_date")
    owned = connection is None
    if owned:
        dsn = os.getenv("DATABASE_URL")
        if not dsn:
            raise RuntimeError("Set DATABASE_URL to a read-only PostgreSQL connection")
        connection = connect(dsn, row_factory=dict_row, options="-c default_transaction_read_only=on")
    try:
        with connection.cursor() as cur:
            cur.execute(QUERIES[template], (start, end))
            return [dict(row) for row in cur.fetchall()]
    finally:
        if owned:
            connection.close()
