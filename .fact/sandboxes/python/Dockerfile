# The sandbox each run gets: git and git-lfs for the clone, Python and uv for `.fact/repo.yaml`'s commands, Node and
# the Claude Code CLI for agent sessions. fact runs everything as `fact` (uid 1000) in /workspace.
ARG UV_VERSION=0.13.9
FROM ghcr.io/astral-sh/uv:${UV_VERSION} AS uv

FROM ubuntu:24.04

ARG NODE_MAJOR=22
ARG PYTHON_VERSION=3.13

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update     && apt-get install --yes --no-install-recommends ca-certificates curl git git-lfs gnupg     && curl --fail --silent --show-error --location "https://deb.nodesource.com/setup_${NODE_MAJOR}.x" | bash -     && apt-get install --yes --no-install-recommends nodejs     && rm -rf /var/lib/apt/lists/*

# no auto-update: `fact` cannot write there, a new CLI comes with a rebuilt image
RUN npm install --global @anthropic-ai/claude-code && npm cache clean --force

COPY --from=uv /uv /uvx /usr/local/bin/

# the base image's own `ubuntu` user holds uid 1000
RUN userdel --remove ubuntu     && useradd --create-home --uid 1000 --shell /bin/bash fact     && mkdir /workspace     && chown fact:fact /workspace

USER fact
ENV PATH=/home/fact/.local/bin:$PATH     UV_PYTHON_PREFERENCE=only-managed     DISABLE_AUTOUPDATER=1
RUN uv python install "${PYTHON_VERSION}"
WORKDIR /workspace
