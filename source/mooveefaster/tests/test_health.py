from fastapi.testclient import TestClient
from redis.exceptions import ConnectionError as RedisConnectionError

from mooveefaster.main import app
from mooveefaster.sessions import redis_client

client = TestClient(app)


def test_health_reports_both_databases():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"postgres": "ok", "redis": "ok"}


def test_health_returns_503_when_redis_is_down(monkeypatch):
    def fail():
        raise RedisConnectionError

    monkeypatch.setattr(redis_client, "ping", fail)
    response = client.get("/health")

    assert response.status_code == 503
    assert response.json() == {"postgres": "ok", "redis": "unavailable"}
