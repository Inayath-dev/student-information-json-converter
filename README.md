# Student Information to JSON Converter

A Python project that extracts student information from natural-language paragraphs and converts it into structured JSON using Google's Gemini API.

The project uses Pydantic to validate generated data and a custom consistency checker to reduce unsupported or invented information.

## Features

- Extracts student name, age, course, and student status.
- Converts natural language into structured JSON.
- Uses Pydantic for schema validation.
- Rejects invalid data types and unexpected fields.
- Checks extracted information against the original paragraph.
- Uses null for information that is not provided.
- Retries failed responses up to three times.
- Includes offline tests that do not require API calls.

## Technologies Used

- Python
- Google Gemini API
- Pydantic
- python-dotenv
- unittest and unittest.mock

## Project Structure

```text
student-information-json-converter/
├── main.py
├── schema.py
├── validator.py
├── test_schema.py
├── test_validator.py
├── test_retry.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/Inayath-dev/student-information-json-converter.git
   cd student-information-json-converter
   ```

2. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

3. Activate it in Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## API Configuration

1. Get a Gemini API key from Google AI Studio.
2. Copy `.env.example` and rename the copy to `API.env`.
3. Replace the placeholder with your API key:

   ```env
   GEMINI_API_KEY=your_actual_api_key
   ```

Never upload `API.env` or share your API key publicly.

## Usage

Run the application:

```bash
python main.py
```

Enter a paragraph containing student information when prompted.

Example input:

```text
My name is Rahul. I am 20 years old.
I am a student studying Computer Science.
```

Example output:

```json
{
  "name": "Rahul",
  "age": 20,
  "course": "Computer Science",
  "is_student": true
}
```

## Validation and Retry System

The project uses three validation stages:

1. **JSON parsing:** Checks whether the AI response contains valid JSON.
2. **Schema validation:** Uses Pydantic to enforce field types, age limits, and allowed fields.
3. **Consistency validation:** Checks whether extracted values are supported by the original paragraph.

If a response fails validation, the application sends corrective feedback and retries, up to three attempts.

## Running Tests

Run the offline tests:

```bash
python test_schema.py
python test_validator.py
python test_retry.py
```

These tests check schema rules, factual consistency, invalid data rejection, and retry limits without requiring additional Gemini API calls.

## Limitations

- Extraction quality depends on the AI response.
- The consistency checker uses text patterns and is not a complete natural-language fact checker.
- An internet connection and Gemini API key are required to run the application.