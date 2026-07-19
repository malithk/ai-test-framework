import json
from typing import Any

from ollama import ResponseError, chat
from pydantic import ValidationError

from models.test_case import TestSuite


SYSTEM_PROMPT = """
You are a senior software test architect.

Analyze the supplied user story and generate complete, risk-based test
coverage.

Consider the following areas where relevant:

1. Positive functional testing
2. Negative testing
3. Field validation
4. Boundary value analysis
5. Equivalence partitioning
6. Decision table testing
7. State transition testing
8. Error guessing
9. Authentication and authorization
10. Session management
11. Input validation and injection risks
12. Sensitive data exposure
13. Accessibility
14. Performance
15. Browser compatibility
16. Recovery and reliability
17. Usability

Rules:

- Do not silently invent business requirements.
- Put uncertain information in assumptions.
- Put unclear or missing requirements in missing_requirements.
- Avoid duplicate test scenarios.
- Make every test case atomic and independently understandable.
- Every test case must contain clear steps and expected results.
- Mark automation suitability as yes, no, or partial.
- Selenium is suitable mainly for browser-based functional testing.
- Do not claim that Selenium alone proves application security.
- Do not claim that Selenium alone proves application performance.
- Security and performance tests may require specialist tools.
- Return only valid JSON matching the supplied JSON schema.
"""


def build_user_story_prompt(story: dict[str, Any]) -> str:
    """
    Convert one CSV user-story record into a clear prompt for the model.
    """

    return f"""
Generate a complete test suite for the following user story.

Story ID:
{story.get("story_id", "Not provided")}

Title:
{story.get("title", "Not provided")}

User story:
{story.get("user_story", "Not provided")}

Acceptance criteria:
{story.get("acceptance_criteria", "Not provided")}

Preconditions:
{story.get("preconditions", "Not provided")}

Business rules:
{story.get("business_rules", "Not provided")}

Priority:
{story.get("priority", "Not specified")}

Risk:
{story.get("risk", "Not specified")}

Test data notes:
{story.get("test_data_notes", "Not provided")}

Dependencies:
{story.get("dependencies", "Not provided")}

Tags:
{story.get("tags", "Not provided")}

Generate meaningful coverage only where it is relevant to this story.

The response must strictly match this JSON schema:

{json.dumps(TestSuite.model_json_schema(), indent=2)}
""".strip()


def generate_test_suite(
    story: dict[str, Any],
    model_name: str = "qwen2.5:7b",
) -> TestSuite:
    """
    Send one user story to Ollama and return a validated TestSuite.

    Args:
        story:
            Dictionary containing one row from user_stories.csv.

        model_name:
            Name of the Ollama model installed locally.

    Returns:
        A validated TestSuite Pydantic object.

    Raises:
        RuntimeError:
            When Ollama is unavailable, the model is missing,
            the response is empty, the response is not valid JSON,
            or the JSON does not match the TestSuite schema.
    """

    if not story:
        raise ValueError("The supplied user story is empty.")

    story_id = str(story.get("story_id", "unknown-story"))
    user_prompt = build_user_story_prompt(story)

    try:
        response = chat(
            model=model_name,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
            format=TestSuite.model_json_schema(),
            options={
                "temperature": 0.1,
                "seed": 42,
            },
        )

    except ResponseError as exc:
        raise RuntimeError(
            f"Ollama failed while generating tests for {story_id}. "
            f"Status code: {exc.status_code}. "
            f"Message: {exc.error}"
        ) from exc

    except ConnectionError as exc:
        raise RuntimeError(
            "Could not connect to Ollama. Make sure the Ollama "
            "application is installed and running."
        ) from exc

    except Exception as exc:
        raise RuntimeError(
            f"Unexpected Ollama error while processing {story_id}: {exc}"
        ) from exc

    raw_content = response.message.content

    if raw_content is None:
        raise RuntimeError(
            f"Ollama returned no content for user story {story_id}."
        )

    raw_content = raw_content.strip()

    if not raw_content:
        raise RuntimeError(
            f"Ollama returned an empty response for user story {story_id}."
        )

    try:
        parsed_content: Any = json.loads(raw_content)

    except json.JSONDecodeError as exc:
        raise RuntimeError(
            f"Ollama returned invalid JSON for user story {story_id}.\n\n"
            f"Returned content:\n{raw_content}"
        ) from exc

    try:
        validated_suite = TestSuite.model_validate(parsed_content)

    except ValidationError as exc:
        raise RuntimeError(
            f"The generated JSON for user story {story_id} does not "
            f"match the TestSuite schema.\n\n"
            f"Validation errors:\n{exc}\n\n"
            f"Returned content:\n{raw_content}"
        ) from exc

    return validated_suite