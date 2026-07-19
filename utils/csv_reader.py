import csv
from pathlib import Path
from typing import Any


def read_user_stories(csv_path: str) -> list[dict[str, Any]]:
    path = Path(csv_path)

    if not path.exists():
        raise FileNotFoundError(f"User-story file was not found: {path}")

    with path.open(mode="r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        stories = list(reader)

    if not stories:
        raise ValueError("The user-story CSV contains no records.")

    required_columns = {
        "story_id",
        "title",
        "user_story",
        "acceptance_criteria",
    }

    missing_columns = required_columns.difference(reader.fieldnames or [])

    if missing_columns:
        raise ValueError(
            f"CSV is missing required columns: {sorted(missing_columns)}"
        )

    return stories