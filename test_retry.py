
"""Automatically test the retry mechanism without Gemini API calls."""

from unittest.mock import patch
from main import main


fake_responses = [
    '{"name": "Rahul", "age": 12}',
    '{"name": "Rahul", "age": "twenty"}',
    '{"name": "Rahul", "age": 20, "course": "Computer Science", "is_student": true, "extra": "invalid"}'
]


class FakeResponse:
    def __init__(self, text):
        self.text = text


class FakeModels:
    def __init__(self):
        self.call_count = 0

    def generate_content(self, **kwargs):
        response = fake_responses[self.call_count]
        self.call_count += 1
        return FakeResponse(response)


class FakeClient:
    def __init__(self, api_key):
        self.models = FakeModels()

    def close(self):
        pass


def test_retry_limit():

    fake_client = FakeClient("fake-key")

    with (
        patch("builtins.input", return_value=(
            "My name is Rahul. I am 20 years old. "
            "I am a student studying Computer Science."
        )),
        patch("main.load_api_key", return_value="fake-key"),
        patch("main.genai.Client", return_value=fake_client)
    ):
        main()

    assert fake_client.models.call_count == 3, (
        f"Expected 3 attempts, got {fake_client.models.call_count}"
    )

    print("\nPASS: Exactly three API attempts were made.")
    print("PASS: All invalid responses were rejected.")
    print("PASS: Retry limit was respected.")


if __name__ == "__main__":
    test_retry_limit()
    print("\nALL RETRY TESTS PASSED!")
