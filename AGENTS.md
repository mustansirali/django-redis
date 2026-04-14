# AGENTS.md

## Cursor Cloud specific instructions

### Project overview

Django REST Framework project (`djangoredis`) backed by Redis. Five scaffolded apps (`searchapi`, `geoapi`, `streamsapi`, `timeseriesapi`, `vectorapi`) — currently stubs with no implemented views/models.

### Required services

| Service | How to start |
|---|---|
| **Redis** | `redis-server --daemonize yes` (must be running on `127.0.0.1:6379`) |
| **Django dev server** | `python3 manage.py runserver 0.0.0.0:8000` |

### Key commands

| Task | Command |
|---|---|
| Install deps | `pip install -r requirements.txt` |
| Run migrations | `python3 manage.py migrate` |
| Run tests | `python3 manage.py test` |
| System check | `python3 manage.py check` |
| Create superuser | `DJANGO_SUPERUSER_PASSWORD=admin123 python3 manage.py createsuperuser --noinput --username admin --email admin@example.com` |

### Non-obvious notes

- There is no `python` alias on this system — always use `python3`.
- Redis must be started manually (`redis-server --daemonize yes`) before running the Django dev server, otherwise caching/session operations will fail with a `ConnectionError`.
- The project uses SQLite (file `db.sqlite3`) as its relational database — no external DB server needed.
- Sessions use Redis as the backend (`SESSION_ENGINE = 'django.contrib.sessions.backends.cache'`), so Redis must be running for login/auth to work.
- Run `python3 manage.py migrate` after pulling changes to apply any new migrations before starting the server.
