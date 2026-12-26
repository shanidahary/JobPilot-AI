"""FastAPI application entry point: creates the app and connects the module routers."""

from fastapi import FastAPI

from app.jobs.router import router as jobs_router

app = FastAPI()

# Adds all /jobs endpoints from the jobs module.
app.include_router(jobs_router)


@app.get("/health")
def health():
    return {"status": "ok"}
