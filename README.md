# Healthcare Backend

A Django REST Framework backend for user authentication, patients, doctors, and patient-doctor assignments. It uses PostgreSQL and JWT bearer tokens.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Create a PostgreSQL database, then set its connection values in `.env`:

```env
SECRET_KEY=replace-with-a-long-random-secret
DEBUG=True
POSTGRES_DB=healthcare
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your-password
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

Run the application:

```bash
python manage.py migrate
python manage.py runserver
```

## API

All endpoints except registration and login require `Authorization: Bearer <access_token>`.

| Method | Endpoint | Purpose |
| --- | --- | --- |
| POST | `/api/auth/register/` | Register with `name`, `email`, and `password` |
| POST | `/api/auth/login/` | Log in with `email` and `password` |
| POST, GET | `/api/patients/` | Create or list the current user's patients |
| GET, PUT, DELETE | `/api/patients/<id>/` | Read, update, or delete a patient you created |
| POST, GET | `/api/doctors/` | Create or list doctors |
| GET, PUT, DELETE | `/api/doctors/<id>/` | Read, update, or delete a doctor you created |
| POST, GET | `/api/mappings/` | Create or list your patient-doctor assignments |
| GET | `/api/mappings/<patient_id>/` | List doctors assigned to one of your patients |
| DELETE | `/api/mappings/<id>/` | Remove an assignment from one of your patients |

Patient payload: `name`, `date_of_birth` (`YYYY-MM-DD`), `gender`, `phone`, and `address`.
Doctor payload: `name`, `specialization`, `phone`, and `email`.

Login and registration return `access` and `refresh` JWTs. Refresh an access token with `POST /api/auth/token/refresh/` and `{ "refresh": "..." }`.
