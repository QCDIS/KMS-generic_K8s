#!/bin/sh
set -e
python manage.py collectstatic --no-input
python manage.py migrate --no-input

gunicorn --worker-tmp-dir /dev/shm opensemanticsearch.wsgi:application --bind 0.0.0.0:8000





