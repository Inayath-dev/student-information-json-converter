
"""Convert student information into validated structured JSON."""

import os
import json
import re
import time

from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai.errors import APIError
from pydantic import ValidationError

from schema import Student
from validator import validate_consistency


# Configuration
MODEL_NAME = "gemini-3.5-flash-lite"
MAX_ATTEMPTS = 3


def load_api_key():
    """Load the Gemini API key from API.env."""

    env_path = Path(__file__).with_name("API.env")
    load_dotenv(env_path)

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("Gemini API key not found in API.env")

    return api_key


def detect_age(text):
    """Find an explicitly stated age in the original paragraph."""

    patterns = [
        r"\b(?:i am|i'm|age(?: is)?|aged)\s*(\d{1,3})\b",
        r"\b(\d{1,3})\s*(?:years?\s*old|yo)\b"
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            return int(match.group(1))

    return None


def create_prompt(user_input):
    """Create the initial extraction prompt."""

    return f"""
Extract student information from the paragraph below.

USER INPUT:
{user_input}

Return a JSON object with exactly these fields:

- name: string or null
- age: integer or null
- course: string or null
- is_student: boolean or null

IMPORTANT RULES:

1. Only extract explicitly stated information.
2. Never invent missing information.
3. Use null for missing information.
4. Never change the user's stated age.
5. Do not use "Unknown" or empty strings.
6. Student status must be explicitly stated.
7. Return valid JSON only.
"""


def create_retry_prompt(user_input, raw_output, error):
    """Give Gemini feedback after an unsuccessful attempt."""

    return f"""
Your previous response failed validation.

ORIGINAL USER INFORMATION:
{user_input}

PREVIOUS RESPONSE:
{raw_output}

VALIDATION ERROR:
{error}

Correct the response using the original information.

Rules:
1. Fix the reported error.
2. Do not invent information.
3. Do not change factual values.
4. Use null for missing information.
5. Return exactly the required four fields.
6. Return valid JSON only.
"""


def main():

    print("STUDENT INFORMATION TO JSON CONVERTER")
    print("-------------------------------------")

    user_input = input(
        "\nEnter student information as a paragraph:\n"
    ).strip()

    if not user_input:
        print("\nError: Input cannot be empty.")
        return

    detected_age = detect_age(user_input)

    if detected_age is not None and not 15 <= detected_age <= 100:
        print("\nVALIDATION FAILED!")
        print(
            f"The provided age ({detected_age}) "
            "must be between 15 and 100."
        )
        return

    try:
        api_key = load_api_key()
    except RuntimeError as error:
        print(f"\nConfiguration error: {error}")
        return

    client = genai.Client(api_key=api_key)

    current_prompt = create_prompt(user_input)
    success = False

    try:

        for attempt in range(1, MAX_ATTEMPTS + 1):

            print(f"\nAttempt {attempt} of {MAX_ATTEMPTS}")

            try:

                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=current_prompt,
                    config={
                        "response_mime_type": "application/json"
                    }
                )

                raw_output = response.text or ""

                if not raw_output.strip():
                    raise ValueError("Gemini returned an empty response.")

                print("\nGemini response:")
                print(raw_output)

                # Parse JSON.
                student_data = json.loads(raw_output)

                # Validate schema.
                student = Student.model_validate(student_data)

                # Validate factual consistency.
                validate_consistency(
                    student,
                    user_input,
                    detected_age
                )

                print("\nSUCCESS! Student data validated.")
                print("\nFinal validated JSON:")
                print(student.model_dump_json(indent=2))

                success = True
                break

            except json.JSONDecodeError as error:

                last_error = f"Invalid JSON: {error}"

                print("\nJSON parsing failed!")
                print(last_error)

            except ValidationError as error:

                last_error = str(error)

                print("\nSchema validation failed!")

                for detail in error.errors():
                    print("Field:", detail["loc"][0])
                    print("Problem:", detail["msg"])

            except ValueError as error:

                last_error = str(error)

                print("\nConsistency validation failed!")
                print(last_error)

            except APIError as error:

                print("\nGemini API error:")
                print(error)

                if attempt < MAX_ATTEMPTS:
                    wait_time = attempt * 5
                    print(f"Retrying in {wait_time} seconds...")
                    time.sleep(wait_time)

                continue

            if attempt < MAX_ATTEMPTS:
                current_prompt = create_retry_prompt(
                    user_input,
                    raw_output,
                    last_error
                )

        if not success:
            print(f"\nAll {MAX_ATTEMPTS} attempts failed.")
            print("Could not generate valid student data.")

    finally:
        client.close()


if __name__ == "__main__":
    main()
