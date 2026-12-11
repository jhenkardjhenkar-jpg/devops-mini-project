import time
from fastapi import FastAPI

app = FastAPI(title="DevOps Mini Project")
START_TIME = time.time()
APP_VERSION = "1.0.0"

@app.get("/")
def home():
    return {"message": "DevOps Pipeline Live!", "version": APP_VERSION}

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "version": APP_VERSION,
        "uptime_seconds": round(time.time() - START_TIME, 2),
    }