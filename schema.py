
"""Define the structure of student information."""

from pydantic import BaseModel, Field, ConfigDict


class Student(BaseModel):
    """Validated student information."""

    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=1)
    age: int | None = Field(default=None, ge=15, le=100)
    course: str | None = Field(default=None, min_length=1)
    is_student: bool | None = None

