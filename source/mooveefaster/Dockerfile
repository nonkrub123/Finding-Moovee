FROM python:3

WORKDIR /usr/source/mooveefaster

RUN pip install uv

# Select everything next to Dockerfile, except its folder.
COPY . .

RUN uv sync

CMD ["uv", "run", "fastapi", "dev", "--host", "0.0.0.0"]

# syntax=docker/dockerfile:1
# FROM python:3

# WORKDIR /usr/source/mooveefaster

# RUN pip install --no-cache-dir uv

# # uv's cache is on a separate mount, so copy files instead of hardlinking
# ENV UV_LINK_MODE=copy

# # 1. Dependencies only: reruns when these two files change
# COPY pyproject.toml uv.lock ./
# RUN --mount=type=cache,target=/root/.cache/uv \
#     uv sync --locked --no-install-project

# # 2. Your code: changes often, so it goes last
# COPY . .
# RUN --mount=type=cache,target=/root/.cache/uv \
#     uv sync --locked

# CMD ["uv", "run", "fastapi", "dev", "--host", "0.0.0.0"]