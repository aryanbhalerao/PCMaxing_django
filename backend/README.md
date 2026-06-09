# PCMaxing — Django backend

Django 6 + Django REST Framework backend for PCMaxing, backed by a local
PostgreSQL database. Replaces the original Express/Supabase backend.

## Stack
- Django 6, Django REST Framework
- PostgreSQL (via `psycopg` 3)
- `django-cors-headers`, `python-dotenv`

## Layout
```
backend/
  manage.py
  pcmaxing/            # project settings + URL config
  catalog/             # the app: Component model, API views, seed data
    models.py          # Component (category, name, price, details=JSONField)
    views.py           # API endpoints (DRF)
    compatibility.py   # component compatibility checks
    fixtures/components.json   # seed data (135 components)
    management/commands/seed.py
  requirements.txt
  .env.example         # copy to .env
```

## Setup (local)

1. **PostgreSQL** — a local server with a `pcmaxing` database and role.
   (Already created for this project. To recreate:)
   ```sql
   CREATE ROLE pcmaxing WITH LOGIN PASSWORD 'pcmaxing_dev_pw';
   CREATE DATABASE pcmaxing OWNER pcmaxing;
   ```

2. **Environment** — copy `.env.example` to `.env` and adjust if needed:
   ```
   cp .env.example .env
   ```

3. **Python deps** (a virtualenv lives in `backend/.venv`):
   ```powershell
   py -m venv .venv
   .venv\Scripts\python -m pip install -r requirements.txt
   ```

4. **Migrate + seed**:
   ```powershell
   .venv\Scripts\python manage.py migrate
   .venv\Scripts\python manage.py seed
   ```

5. **Run**:
   ```powershell
   .venv\Scripts\python manage.py runserver 8000
   ```

## API

All endpoints are served at both `/api/...` (used by the Vite dev proxy) and
`/_/backend/api/...` (the path the built SPA calls).

| Method | Path | Description |
| ------ | ---- | ----------- |
| GET  | `/api/components` | List components. Query: `category`, `search`, `sort` (`price_asc` \| `price_desc`) |
| GET  | `/api/components/<id>` | Single component |
| GET  | `/api/categories` | Distinct category names |
| GET  | `/api/categories/<category>/components` | Components in a category, by price |
| POST | `/api/compatibility` | Body `{ "parts": { "CPU": {...}, ... } }` → `{ "issues": [...] }` |

## Frontend

The React app in `../frontend` is served two ways:

- **Dev**: `npm run dev` (Vite on :5173) proxies `/_/backend` → this server on :8000.
- **Served by Django**: run `npm run build` in `../frontend`; Django serves
  `frontend/dist` (assets + SPA fallback) directly at `/`.
