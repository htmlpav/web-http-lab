STAR_HEAD_DONE = True
STAR_PATCH_DONE = False
STAR_DELETE_DONE = True
from db import get_all_notes, get_note_by_id, create_note, note_exists, delete_note
from fastapi import FastAPI, HTTPException, Response
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

app = FastAPI(title="Notes API", version="0.1.0")


class NoteCreate(BaseModel):
    title: str = Field(min_length=1, max_length=80)
    content: str = Field(min_length=1, max_length=500)


client = TestClient(app)

@app.head("/notes/{note_id}")
def head_note(note_id: int):
    if not note_exists(note_id):
        raise HTTPException(status_code=404, detail="Note not found")
    return Response(
        status_code = 200,
        headers={"x-note-exists": "true"}
    )

@app.delete("/notes/{note_id}", status_code=204)
def delete_note_endpoint(note_id: int):
    if not delete_note(note_id):
        raise HTTPException(status_code=404, detail="Note not found")

    return Response(status_code=204)


@app.get("/notes/{note_id}")
def get_note(note_id : int):
    note = get_note_by_id(note_id)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return {
        "id": note[0],
        "title" : note[1],
        "content": note[2]
    }

@app.get("/notes")
def get_notes():
    return [
        {"id": row[0], "title" : row[1], "content" : row[2]}
        for row in get_all_notes()
    ]

@app.post("/notes", status_code=201)
def create_note_endpoint(note: NoteCreate):
    new_note = create_note(note.title, note.content)

    return {
        "id": new_note[0],
        "title": new_note[1],
        "content": new_note[2]
    }

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/hello")
def hello():
    return {"message": "Hello from Notes API"}
