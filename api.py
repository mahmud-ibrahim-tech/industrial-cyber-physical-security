from fastapi import FastAPI, Query
from storage import list_events
app = FastAPI(title="Industrial Simulation API", version="1.0")
@app.get("/health")
def health():
    return {"status": "ok", "mode": "simulation"}
@app.get("/events")
def events(limit: int = Query(100, ge=1, le=1000)):
    return list_events(limit)
@app.get("/incidents")
def incidents(limit: int = Query(100, ge=1, le=1000)):
    return [e for e in list_events(limit) if e["alerts"]]
