from schema import Student
from pydantic import ValidationError

student = Student(
    name="Rahul",
    age=20,
    course="Computer Science",
    is_student=True
)

print("VALID DATA:")
print(student.model_dump_json(indent=2))

try:
    Student(
        name="Rahul",
        age=12,
        course="Computer Science",
        is_student=True
    )
except ValidationError:
    print("\nINVALID DATA REJECTED SUCCESSFULLY!")