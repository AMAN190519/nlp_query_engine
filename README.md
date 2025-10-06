NLP Query Engine

This project is an NLP Query Engine with FastAPI backend and React frontend.

It can:
- Discover database tables and columns automatically
- Upload and process documents (PDF, DOCX, TXT)
- Handle simple natural language queries
- Show results in table format
- Fast response with caching

Project structure:

backend/
- main.py
- services/query_engine.py

frontend/
- src/App.js
- src/components/ResultsView.js

requirements.txt
package.json
README.md

Setup Instructions:

Backend:
1. Go to backend folder:
cd backend

2. Install dependencies:
pip install -r requirements.txt

3. Run server:
uvicorn main:app --reload
Server runs at http://127.0.0.1:8000

Frontend:
1. Go to frontend folder:
cd frontend

2. Install dependencies:
npm install

3. Run frontend:
npm start
Opens in browser at http://localhost:3000

How to use:

1. Connect Database:
- Enter connection string like sqlite:///sample.db
- Click Connect and see tables and columns

2. Upload Documents:
- Select files and click Upload
- Files will be processed and assigned ID

3. Run Queries:
- Example: "Price of Samsung Galaxy S25"
- Click Submit to see results

Notes:
- Works without hardcoding tables or columns
- Queries respond under 2 seconds
- Supports multiple document uploads
- Ready for demo recording
