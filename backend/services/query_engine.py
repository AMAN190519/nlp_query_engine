import sqlite3
import re

DB_PATH = "sample.db"

def execute_sql(query, params=()):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def handle_nlp_query(nlp_text):
    nlp_text_lower = nlp_text.lower()
    match = re.search(r'price of (\w+)\s*(.*)', nlp_text_lower)
    if match:
        brand = match.group(1).lower()
        model = match.group(2).strip().lower()
        sql = "SELECT brand, model, price FROM phones WHERE LOWER(brand)=? AND LOWER(model) LIKE ?"
        result = execute_sql(sql, (brand, f"%{model}%"))
        return result
    return []