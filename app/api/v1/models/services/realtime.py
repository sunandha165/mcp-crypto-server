# app/services/realtime.py
from fastapi import Request
from fastapi.responses import StreamingResponse
import asyncio
import json

async def sse_generator(exchange, symbol):
    while True:
        # fetch (or read from cache)
        data = await fetch_ticker(exchange, symbol)
        yield f"data: {json.dumps(data)}\n\n"
        await asyncio.sleep(1)

async def sse_endpoint(exchange: str, symbol: str):
    return StreamingResponse(sse_generator(exchange, symbol), media_type="text/event-stream")
