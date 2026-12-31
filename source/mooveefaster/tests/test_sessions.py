import time

from mooveefaster.sessions import create_session, get_session_user_id


def test_session_returns_user_then_expires():
    session_id = create_session(user_id=42, ttl_seconds=1)
    assert get_session_user_id(session_id) == 42

    time.sleep(1.2)
    assert get_session_user_id(session_id) is None


def test_unknown_session_returns_none():
    assert get_session_user_id("does-not-exist") is None
