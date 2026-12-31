import pytest
from sqlalchemy.exc import IntegrityError

from mooveefaster.models import Favorite, Movie, User


def add_user(db, username="test-user"):
    user = User(username=username, password_hash="not-a-real-hash")
    db.add(user)
    db.flush()
    return user


def add_movie(db, tmdb_id=-1):
    # Real TMDB IDs are positive, so this can't clash with real data.
    movie = Movie(
        tmdb_id=tmdb_id,
        title="Dune",
        genres=["Science Fiction", "Adventure"],
        avg_rating=7.8,
        vote_count=10,
    )
    db.add(movie)
    db.flush()
    return movie


def test_movie_keeps_decimal_rating_and_genres(db):
    movie = add_movie(db)
    db.refresh(movie)

    assert movie.avg_rating == 7.8
    assert movie.genres == ["Science Fiction", "Adventure"]
    assert movie.year is None


def test_duplicate_username_is_rejected(db):
    add_user(db)

    with pytest.raises(IntegrityError, match="uq_users_username"):
        add_user(db)


def test_duplicate_tmdb_id_is_rejected(db):
    add_movie(db)

    with pytest.raises(IntegrityError, match="uq_movies_tmdb_id"):
        add_movie(db)


def test_duplicate_favorite_is_rejected(db):
    ids = {"user_id": add_user(db).user_id, "movie_id": add_movie(db).movie_id}
    db.add(Favorite(**ids))
    db.flush()
    db.expunge_all()

    db.add(Favorite(**ids))
    with pytest.raises(IntegrityError, match="pk_favorites"):
        db.flush()


def test_favorite_needs_an_existing_movie(db):
    db.add(Favorite(user_id=add_user(db).user_id, movie_id=-1))

    with pytest.raises(IntegrityError, match="fk_favorites_movie_id_movies"):
        db.flush()
