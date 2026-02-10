# CLAUDE.md — AI Assistant Guide for Social-project

## Project Overview

This is a Django-based social project repository. It is currently in a **skeleton/bootstrap state** — only the CI/CD workflow has been committed. The actual Django application code (manage.py, apps, models, views, templates, etc.) has not yet been added.

## Repository Structure

```
Social-project/
├── .github/
│   └── workflows/
│       └── django.yml    # CI/CD pipeline configuration
├── CLAUDE.md             # This file — AI assistant guide
```

### Missing (Expected) Files

The following files are referenced by the CI workflow or expected in a standard Django project but do not yet exist:

- `manage.py` — Django project entry point
- `requirements.txt` — Python dependencies (referenced in CI)
- `<project_name>/settings.py` — Django settings
- `<project_name>/urls.py` — URL routing
- `<project_name>/wsgi.py` / `asgi.py` — Server interfaces
- App directories with `models.py`, `views.py`, `urls.py`, `templates/`, etc.

## Tech Stack

- **Framework:** Django (Python)
- **Target Python versions:** 3.7, 3.8, 3.9 (per CI matrix)
- **Test runner:** `python manage.py test` (Django default)
- **Database:** Not configured (Django defaults to SQLite)

## CI/CD

**Workflow:** `.github/workflows/django.yml` — "Django CI"

- **Triggers:** Push to `main`, pull requests against `main`
- **Runs on:** `ubuntu-latest`
- **Strategy:** Matrix build across Python 3.7, 3.8, 3.9 (max 4 parallel)
- **Steps:**
  1. Checkout code
  2. Set up Python
  3. `pip install -r requirements.txt`
  4. `python manage.py test`

## Development Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the development server
python manage.py runserver

# Run tests
python manage.py test

# Create migrations after model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

## Branch Strategy

- `main` — Production branch; CI runs on push and PRs
- Feature branches should target `main` via pull request

## Conventions for AI Assistants

1. **Do not assume code exists.** This repository is in early bootstrap. Verify file existence before referencing or modifying files.
2. **Follow Django conventions** — standard project layout, app-based architecture, class-based or function-based views as appropriate.
3. **Keep dependencies in `requirements.txt`** — one package per line, pinned versions preferred.
4. **Write tests** — Django's built-in test framework (`django.test.TestCase`). Tests must pass via `python manage.py test`.
5. **CI compatibility** — all changes must work across Python 3.7, 3.8, and 3.9.
6. **No secrets in code** — use environment variables for sensitive configuration (database credentials, secret keys, API keys).
7. **Commit messages** — use clear, descriptive messages summarizing the change.
