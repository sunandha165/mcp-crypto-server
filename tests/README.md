# MCP-Server

Python-based MCP demo server.  
Run:

python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000

Tests run:

pytest -q
