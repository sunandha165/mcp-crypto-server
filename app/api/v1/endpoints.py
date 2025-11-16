from fastapi import APIRouter, HTTPException, Query
from app.services.fetcher import fetch_ticker, fetch_ohlcv
from app.utils.cache import cache_get_ticker

router = APIRouter()   # <-- THIS LINE IS MISSING, ADD IT

@router.get("/ping")
async def ping():
    return {"status": "ok"}

@router.get("/ticker")
async def ticker(exchange: str = Query("binance"), symbol: str = Query("BTC/USDT")):
    cached = cache_get_ticker(exchange, symbol)
    if cached:
        return {"data": cached}

    data = await fetch_ticker(exchange, symbol)
    return {"data": data}
