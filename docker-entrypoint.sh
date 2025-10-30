#!/usr/bin/env sh
set -e

# Apply database migrations
python manage.py migrate --noinput

# Start the server (use provided CMD)
exec "$@"
