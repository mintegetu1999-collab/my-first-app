import os
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="MARKET AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict to your GitHub Pages URL after testing.
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

TWELVE_DATA_API_KEY = os.getenv("TWELVE_DATA_API_KEY", "")

@app.get("/")
def home():
    return {"status": "MARKET AI backend is running"}

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/api/series")
async def series(symbol: str = "EUR/USD", interval: str = "1h", outputsize: int = 100):
    if not TWELVE_DATA_API_KEY:
        raise HTTPException(status_code=503, detail="Market data API key is not configured.")
    params = {
        "symbol": symbol,
        "interval": interval,
        "outputsize": min(max(outputsize, 20), 500),
        "apikey": TWELVE_DATA_API_KEY,
    }
    async with httpx.AsyncClient(timeout=25) as client:
        response = await client.get("https://api.twelvedata.com/time_series", params=params)
    if response.status_code != 200:
        raise HTTPException(status_code=502, detail="Market data provider request failed.")
    data = response.json()
    if "values" not in data:
        raise HTTPException(status_code=502, detail=data.get("message", "No market data returned."))
    return data
