from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from services.github_service import fetch_github
from services.arxiv_service import fetch_arxiv
from drift_engine import calculate_drift

app = FastAPI(title="FALX Structural Intelligence Engine")

# CORS para permitir seu frontend acessar
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # depois você pode restringir
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/github")
async def github_feed():
    data = await fetch_github()
    return data

@app.get("/api/arxiv")
async def arxiv_feed():
    data = await fetch_arxiv()
    return data

@app.get("/api/drift")
async def drift_index():
    github_data = await fetch_github()
    drift = calculate_drift(github_data)
    return drift
