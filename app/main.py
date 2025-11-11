from fastapi import FastAPI

app = FastAPI(title="FastAPI Calculator")

@app.get("/")
def read_root():
    return {"status": "ok", "message": "FastAPI + PostgreSQL + pgAdmin is running"}
