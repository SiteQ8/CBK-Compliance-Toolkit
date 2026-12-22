"""Serves the dashboard in docs/ on port 8000."""
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="CBK Compliance Toolkit", version="1.0.0")


@app.get("/health")
async def health():
    return {"status": "healthy", "version": "1.0.0"}


# mounted last, so that it does not answer for /health
app.mount("/", StaticFiles(directory="docs", html=True), name="site")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
