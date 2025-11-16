# app/utils/cache.py
import time
from typing import Any, Optional

_cache = {}
TTL = 5  # seconds

def cache_set(key: str, value: Any, ttl: int = TTL):
    _cache[key] = (value, time.time() + ttl)

def cache_get(key: str) -> Optional[Any]:
    entry = _cache.get(key)
    if not entry: 
        return None
    value, expires_at = entry
    if time.time() > expires_at:
        del _cache[key]
        return None
    return value

def cache_get_ticker(exchange: str, symbol: str):
    return cache_get(f"ticker:{exchange}:{symbol}")

def cache_set_ticker(exchange: str, symbol: str, value: Any):
    return cache_set(f"ticker:{exchange}:{symbol}", value)
