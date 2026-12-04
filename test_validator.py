"""Test the consistency validator."""

from schema import Student
from validator import validate_consistency


# Test 1: Valid information should be accepted.
student = Student(
    name="Rahul",
    age=20,
    course="Computer Science",
    is_student=True
)

validate_consistency(
    student,
    "My name is Rahul. I am 20 years old. "
    "I am a student studying Computer Science.",
    20
)

print("TEST 1 PASSED: Valid information accepted.")


# Test 2: Missing information should be accepted as null.
student = Student(
    name=None,
    age=None,
    course="Computer Science",
    is_student=None
)

validate_consistency(
    student,
    "I am studying Computer Science.",
    None
)

print("TEST 2 PASSED: Missing information accepted as null.")


# Test 3: An invented name should be rejected.
student = Student(
    name="Arun",
    age=20,
    course="Computer Science",
    is_student=True
)

try:
    validate_consistency(
        student,
        "My name is Rahul. I am 20 years old. "
        "I am a student studying Computer Science.",
        20
    )
    print("TEST 3 FAILED: Invented name was accepted.")

except ValueError:
    print("TEST 3 PASSED: Invented name rejected.")


# Test 4: A changed age should be rejected.
student = Student(
    name="Rahul",
    age=25,
    course="Computer Science",
    is_student=True
)

try:
    validate_consistency(
        student,
        "My name is Rahul. I am 20 years old. "
        "I am a student studying Computer Science.",
        20
    )
    print("TEST 4 FAILED: Changed age was accepted.")

except ValueError:
    print("TEST 4 PASSED: Changed age rejected.")


print("\nALL VALIDATOR TESTS COMPLETED.")

