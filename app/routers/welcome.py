from fastapi import APIRouter  # pyright: ignore[reportMissingImports]

router = APIRouter(
    prefix="/welcome",
    tags=["Welcome"]
)

@router.get("/")
def welcome_message():
    return {"message": "Welcome to FastAPI Test Project 🎉"}