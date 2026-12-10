
# Notes API

A simple REST API for managing notes, built with Python, FastAPI, and PostgreSQL.

## Features

- Create a new note
- Get all notes
- Get a note by ID
- Check whether a note exists using the HEAD method
- Delete a note by ID
- Store notes in PostgreSQL
- Validate input data using Pydantic

## Technologies

- Python 3.10+
- FastAPI
- PostgreSQL
- Psycopg 3
- python-dotenv
- Pydantic

## Project Structure

```text
.
├── main.py
├── db.py
├── schema.sql
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/htmlpav/web-http-lab.git
cd web-http-lab
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Database Setup

1. Create a PostgreSQL database named `notes_db`.
2. Create a PostgreSQL user named `notes_user`.
3. Execute the SQL commands from `schema.sql` to create the `notes` table.

## Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://notes_user:YOUR_PASSWORD@localhost:5432/notes_db
```

Replace `YOUR_PASSWORD` with your PostgreSQL user's password.

## Running the Application

Start the development server:

```bash
uvicorn main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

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

## License

This project was created for educational purposes.
