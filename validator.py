
"""Check extracted student data against the original paragraph."""

import re


def validate_consistency(student, original_text, detected_age):
    """Verify that extracted information is supported by the input."""

    text = original_text.casefold()

    # Check age
    if detected_age is None and student.age is not None:
        raise ValueError("Gemini invented an age.")

    if detected_age is not None and student.age != detected_age:
        raise ValueError("Gemini changed the provided age.")

    # Check name
    if student.name is not None:
        name = student.name.casefold()

        name_patterns = [
            rf"\bmy name is\s+{re.escape(name)}\b",
            rf"\bi am\s+{re.escape(name)}\b",
            rf"\bi'm\s+{re.escape(name)}\b",
        ]

        if not any(re.search(pattern, text) for pattern in name_patterns):
            raise ValueError(
                f"Name '{student.name}' was not explicitly provided."
            )

    # Check course
    if student.course is not None:
        if student.course.casefold() not in text:
            raise ValueError(
                f"Course '{student.course}' was not explicitly provided."
            )

    # Check student status
    if student.is_student is True:
        positive_patterns = [
            r"\bi am a student\b",
            r"\bi'm a student\b",
        ]

        if not any(re.search(pattern, text) for pattern in positive_patterns):
            raise ValueError(
                "Student status was not explicitly confirmed."
            )

    if student.is_student is False:
        negative_patterns = [
            r"\bi am not a student\b",
            r"\bi'm not a student\b",
            r"\bi am not currently studying\b",
        ]

        if not any(re.search(pattern, text) for pattern in negative_patterns):
            raise ValueError(
                "Non-student status was not explicitly confirmed."
            )

    return True
