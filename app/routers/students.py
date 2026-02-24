from fastapi import APIRouter  # pyright: ignore[reportMissingImports]
from pydantic import BaseModel  # pyright: ignore[reportMissingImports]

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


class Student(BaseModel):
    id: int
    name: str
    age: int
    grade: str
    email: str


# Sample student data
STUDENTS = [
    Student(id=1, name="Alice Johnson", age=20, grade="A", email="alice.johnson@example.com"),
    Student(id=2, name="Bob Smith", age=22, grade="B+", email="bob.smith@example.com"),
    Student(id=3, name="Carol Williams", age=21, grade="A-", email="carol.williams@example.com"),
    Student(id=4, name="David Brown", age=23, grade="B", email="david.brown@example.com"),
    Student(id=5, name="Emma Davis", age=20, grade="A+", email="emma.davis@example.com"),
]


@router.get("/", response_model=list[Student])
def get_students():
    return STUDENTS
