import logging

from fastapi import FastAPI, Response, status
from redis.exceptions import RedisError
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from mooveefaster.database import engine
from mooveefaster.sessions import redis_client

logger = logging.getLogger(__name__)

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


def _postgres_ok() -> bool:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError:
        logger.exception("Postgres health check failed")
        return False
    return True


def _redis_ok() -> bool:
    try:
        redis_client.ping()
    except RedisError:
        logger.exception("Redis health check failed")
        return False
    return True


@app.get("/health")
def health(response: Response):
    checks = {"postgres": _postgres_ok(), "redis": _redis_ok()}
    if not all(checks.values()):
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return {name: "ok" if ok else "unavailable" for name, ok in checks.items()}
