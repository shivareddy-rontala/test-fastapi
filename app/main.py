from fastapi import FastAPI  # pyright: ignore[reportMissingImports]
from app.routers import welcome, students

app = FastAPI()

app.include_router(welcome.router)
app.include_router(students.router)

@app.get("/")
def root():
    return {"message": "FastAPI Project Running Successfully 🚀"}