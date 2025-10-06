# debug_db.py
import sqlite3
import json
import os
from services import query_engine

DB = "sample.db"

def print_db_rows():
    if not os.path.exists(DB):
        print("sample.db NOT FOUND at", os.path.abspath(DB))
        return
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT id, brand, model, price FROM phones")
    rows = cur.fetchall()
    conn.close()
    print("DB rows (id, brand, model, price):")
    if not rows:
        print("  <NO ROWS>")
    else:
        for r in rows:
            print(" ", r)

def test_queries():
    tests = [
        "What is the price of iPhone 15?",
        "What is the price of iphone15?",
        "Price of OnePlus 12",
        "price of Samsung Galaxy S25"
    ]
    print("\nTesting service.query_engine.handle_nlp_query results:")
    for q in tests:
        try:
            res = query_engine.handle_nlp_query(q)
        except Exception as e:
            res = f"EXCEPTION: {e}"
        print(f" Query: {q!r}\n  -> {json.dumps(res)}")

if __name__ == "__main__":
    print_db_rows()
    test_queries()