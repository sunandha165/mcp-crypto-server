from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_ping():
    r = client.get("/api/v1/ping")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_ticker_mock(monkeypatch):
    # monkeypatch fetcher.fetch_ticker to return dummy
    async def dummy_ticker(exchange, symbol): return {"symbol": symbol, "last": 100}
    import app.api.v1.endpoints as ep
    monkeypatch.setattr("app.services.fetcher.fetch_ticker", dummy_ticker)
    r = client.get("/api/v1/ticker?exchange=binance&symbol=BTC/USDT")
    assert r.status_code == 200
    assert r.json()["data"]["symbol"] == "BTC/USDT"
