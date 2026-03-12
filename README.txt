
mmWave Compliance Dashboard (Frontend + Backend)

Files:
- dashboard.html : Frontend spectrum dashboard
- server.py : WebSocket backend generating RF spectrum data

Requirements:
Python 3.9+
pip install websockets numpy

Run backend:
python server.py

Then open:
dashboard.html

The dashboard will connect to:
ws://localhost:8080
