FROM python:3.11-slim-bookworm@sha256:41161d378d6f09dec7f9b2cae08fa6874ad98b794723cf2f78c4a378a78b33c0

RUN python -m pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
