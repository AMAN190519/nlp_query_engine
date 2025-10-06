from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel
from typing import List
from services.schema_discovery import SchemaDiscovery
from services.document_processor import DocumentProcessor
from services.query_engine import QueryEngine

router = APIRouter()  # Router object

class DBConnection(BaseModel):
    connection_string: str

class QueryRequest(BaseModel):
    query: str

# --- Step 1: Connect database ---
@router.post("/connect-database")
async def connect_database(db: DBConnection):
    try:
        schema = SchemaDiscovery().analyze_database(db.connection_string)
        return {"success": True, "schema": schema}
    except Exception as e:
        return {"success": False, "error": str(e)}

# --- Step 2: Upload documents ---
@router.post("/upload-documents")
async def upload_documents(files: List[UploadFile] = File(...)):
    doc_processor = DocumentProcessor()
    results = []

    for file in files:
        content = await file.read()
        text = content.decode("utf-8", errors="ignore")  # simple text extraction
        doc_id = doc_processor.process_document(file.filename, text)
        results.append({"file_name": file.filename, "doc_id": doc_id})

    return {"success": True, "processed_files": results}

# --- Step 3: Query Endpoint ---
@router.post("/query")
async def query_endpoint(request: QueryRequest):
    """
    Process natural language query
    Returns results from DB and documents
    """
    qe = QueryEngine()
    result = qe.process_query(request.query)
    return {"result": result}