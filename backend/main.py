from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi import APIRouter
from pydantic import BaseModel
import sqlite3
import os
import uuid
from services.query_engine import handle_nlp_query

app = FastAPI(title="NLP Query Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_PATH = "sample.db"

def init_db():
    if not os.path.exists(DB_PATH):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS phones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            brand TEXT,
            model TEXT,
            price INTEGER
        )
        """)
        # Optional: add sample data
        cursor.execute("INSERT INTO phones (brand, model, price) VALUES ('Apple','iPhone 15',139999)")
        cursor.execute("INSERT INTO phones (brand, model, price) VALUES ('Samsung','Galaxy S25',89999)")
        cursor.execute("INSERT INTO phones (brand, model, price) VALUES ('OnePlus','12',69999)")
        conn.commit()
        conn.close()

init_db()

class SchemaDiscovery:
    def analyze_database(self, connection_string: str):
        conn = sqlite3.connect("sample.db")
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        schema = {}
        for t in tables:
            table_name = t[0]
            cursor.execute(f"PRAGMA table_info({table_name});")
            cols = [c[1] for c in cursor.fetchall()]
            schema[table_name] = {"columns": cols, "relationships": []}
        conn.close()
        return schema

class DBConnection(BaseModel):
    connection_string: str

router = APIRouter()

@router.post("/api/connect-database")
async def connect_database(db: DBConnection):
    try:
        schema = SchemaDiscovery().analyze_database(db.connection_string)
        return {"success": True, "schema": schema}
    except Exception as e:
        return {"success": False, "error": str(e)}

@router.post("/api/upload-documents")
async def upload_documents(files: list[UploadFile] = File(...)):
    processed = []
    for file in files:
        doc_id = str(uuid.uuid4())
        content = await file.read()
        with open(f"uploaded_{file.filename}", "wb") as f:
            f.write(content)
        processed.append({"file_name": file.filename, "doc_id": doc_id})
    return {"success": True, "processed_files": processed}

@app.post("/api/query")
async def query_endpoint(request: dict):
    query_text = request.get("query")
    result = handle_nlp_query(query_text)
    return {"result": result}

app.include_router(router)