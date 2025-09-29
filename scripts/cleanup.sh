#!/usr/bin/env bash
set -e
docker compose down -v || true
docker system prune -f || true
