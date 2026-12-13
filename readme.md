# Notes API

A REST API for managing notes, built with Python, FastAPI, and PostgreSQL. The application is containerized using Docker and Docker Compose.

## Features

- Create a new note
- Get all notes
- Get a note by ID
- Check whether a note exists using the HEAD method
- Delete a note by ID
- Store notes in PostgreSQL
- Validate input data using Pydantic
- Automatically initialize the database schema
- Healthcheck for PostgreSQL
- Persistent database storage using Docker volumes

## Technologies

- Python 3.10+
- FastAPI
- PostgreSQL 16
- Psycopg 3
- Pydantic
- python-dotenv
- Docker
- Docker Compose

## Project Structure

```text
.
├── main.py
├── db.py
├── schema.sql
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── .dockerignore
├── .gitignore
└── README.md
```

## Running with Docker Compose

### Prerequisites

- Docker Desktop
- Docker Compose

### 1. Clone the repository

```bash
git clone https://github.com/htmlpav/web-http-lab.git
cd web-http-lab
```

### 2. Start the application

```bash
docker compose up -d --build
```

This command builds the API image and starts two services:

- **api** — FastAPI application
- **db** — PostgreSQL database

Docker Compose automatically creates a shared network between the services.

### 3. Check container status

```bash
docker compose ps
```

PostgreSQL should have the `healthy` status after passing its healthcheck.

### 4. Access the API

- API: http://localhost:8000
- Interactive documentation: http://localhost:8000/docs
- Health endpoint: http://localhost:8000/health

## Docker Compose Configuration

- PostgreSQL uses a named volume (`postgres_data`) to persist database data.
- The `schema.sql` file is automatically executed when PostgreSQL initializes a new database.
- PostgreSQL readiness is checked using `pg_isready`.
- The API depends on the database healthcheck through `condition: service_healthy`.
- The API connects to PostgreSQL using the service name `db`.

## Useful Docker Commands

Stop and remove containers and the Compose network:

```bash
docker compose down
```

Start the services again:

```bash
docker compose up -d
```

View logs:

```bash
docker compose logs
```

View API logs:

```bash
docker compose logs api
```

View database logs:

```bash
docker compose logs db
```

Stop containers and remove volumes:

```bash
docker compose down -v
```

**Warning:** `docker compose down -v` deletes the PostgreSQL volume and all data stored in it.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/notes` | Get all notes |
| GET | `/notes/{note_id}` | Get a note by ID |
| POST | `/notes` | Create a new note |
| HEAD | `/notes/{note_id}` | Check if a note exists |
| DELETE | `/notes/{note_id}` | Delete a note |
| GET | `/health` | Check API health |
| GET | `/hello` | Greeting endpoint |

## Note Validation

Each note contains:

- `title` — required string, 1–80 characters
- `content` — required string, 1–500 characters

Example request:

```json
{
  "title": "My first note",
  "content": "This is a test note."
}
```

## License

This project was created for educational purposes.