from fastapi import FastAPI
from .logconfig import setup_logging
from .sync.sync_logic import run_sync

app = FastAPI()
setup_logging()

@app.get("/health")
def health_check():
    return {"status": "OK"}

@app.post("/sync/run")
def sync():
    return run_sync()
