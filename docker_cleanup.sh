#!/usr/bin/env bash
set -euo pipefail

echo "=== 1) Disk and Docker usage ==="
df -h
echo
df -ih
echo
docker system df
echo
sudo du -sh /var/lib/docker/* 2>/dev/null | sort -h || true
echo

echo "=== 2) Current containers ==="
docker ps -a
echo

echo "=== 3) Cleanup ==="
docker container prune -f
docker system prune -f
docker volume prune -f
echo

echo "=== 4) Builder cache ==="
if docker buildx version >/dev/null 2>&1; then
    docker buildx du || true
    docker buildx prune -a -f
else
    docker builder prune -a -f
fi

echo
echo "=== Cleanup complete ==="
