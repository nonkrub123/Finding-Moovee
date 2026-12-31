import secrets

from redis import Redis

from mooveefaster.config import settings

SESSION_TTL_SECONDS = 60 * 60 * 24 * 7  # 7 days

redis_client = Redis.from_url(
    settings.redis_url,
    decode_responses=True,
    socket_connect_timeout=3,
    socket_timeout=3,
)


def _key(session_id: str) -> str:
    return f"session:{session_id}"


def create_session(user_id: int, ttl_seconds: int = SESSION_TTL_SECONDS) -> str:
    session_id = secrets.token_urlsafe(32)
    redis_client.set(_key(session_id), user_id, ex=ttl_seconds)
    return session_id


def get_session_user_id(session_id: str) -> int | None:
    user_id = redis_client.get(_key(session_id))
    return None if user_id is None else int(user_id)
