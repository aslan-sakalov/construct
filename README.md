# Construct

Construct is an AI-assisted learning platform designed to help software developers adapt to the AI era and help new developers acquire practical software engineering skills.

## Technology Stack

### Frontend

- React
- JavaScript
- Vite
- ESLint

### Backend

- Python 3.14
- Django
- Django REST Framework
- Psycopg
- python-dotenv

### Database

- PostgreSQL 15

## Project Structure

```text
construct/
├── backend/
├── frontend/
├── docs/
├── .gitignore
├── .nvmrc
└── README.md
```

## Prerequisites

- Python 3.14
- Node.js 24
- npm
- PostgreSQL 15
- Git

## Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Create the local environment configuration:

```bash
cp .env.example .env
```

Generate a Django secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Configure the generated secret key and database credentials in `.env`.

## Database Setup

Connect to PostgreSQL using an administrative role:

```bash
psql -d postgres
```

Create a development database role:

```sql
CREATE ROLE construct_user WITH LOGIN CREATEDB;
```

Set the role password:

```sql
\password construct_user
```

Create the database:

```sql
CREATE DATABASE construct OWNER construct_user;
```

Exit PostgreSQL:

```sql
\q
```

Ensure the database credentials match the values in `backend/.env`.

Apply database migrations:

```bash
python manage.py migrate
```

Start the backend server:

```bash
python manage.py runserver
```

Backend URL: http://localhost:8000

## Frontend Setup

Open a separate terminal from the project root:

```bash
cd frontend
nvm use
npm ci
npm run dev
```

Frontend URL: http://localhost:5173

## API Endpoints

| Method | Endpoint       | Description          |
| ------ | -------------- | -------------------- |
| GET    | `/api/health/` | Backend health check |

## Testing

From the backend directory with the virtual environment activated:

```bash
python manage.py test core
```

## Security

- Never commit `.env` files.
- Never expose database credentials.
- Never commit actual Django secret keys.
- Use `.env.example` as a configuration template.

## Project Status

Currently under active development.
