import json
from pathlib import Path

from agents.coverage_agent import generate_test_suite
from agents.critic_agent import review_test_suite
from utils.csv_reader import read_user_stories


INPUT_FILE = "data/user_stories.csv"
OUTPUT_FILE = Path("data/generated_test_cases.json")


def main() -> None:
    stories = read_user_stories(INPUT_FILE)
    generated_suites = []

    for story in stories:
        print(f"Generating coverage for {story['story_id']}...")

        suite = generate_test_suite(story)
        review = review_test_suite(suite)

        if review.errors:
            print(f"Rejected {story['story_id']}:")
            for error in review.errors:
                print(f"  ERROR: {error}")
            continue

        for warning in review.warnings:
            print(f"  WARNING: {warning}")

        generated_suites.append(suite.model_dump())

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(
        json.dumps(generated_suites, indent=2),
        encoding="utf-8",
    )

    print(f"Generated test suites saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()