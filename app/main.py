from fastapi import FastAPI

app = FastAPI(
    title="InfraAI",
    description="AI engine for Infra Shield",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "service": "InfraAI",
        "status": "running",
        "version": "0.1.0",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }