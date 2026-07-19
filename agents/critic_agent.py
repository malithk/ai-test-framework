from collections import Counter

from models.test_case import TestSuite


class ReviewResult:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    @property
    def approved(self) -> bool:
        return not self.errors


def review_test_suite(test_suite: TestSuite) -> ReviewResult:
    result = ReviewResult()

    test_ids = [test.test_id for test in test_suite.test_cases]
    duplicate_ids = [
        test_id
        for test_id, count in Counter(test_ids).items()
        if count > 1
    ]

    if duplicate_ids:
        result.errors.append(
            f"Duplicate test IDs detected: {duplicate_ids}"
        )

    normalized_titles = [
        test.title.strip().lower()
        for test in test_suite.test_cases
    ]

    duplicate_titles = [
        title
        for title, count in Counter(normalized_titles).items()
        if count > 1
    ]

    if duplicate_titles:
        result.warnings.append(
            f"Possible duplicate scenarios: {duplicate_titles}"
        )

    for test in test_suite.test_cases:
        if not test.steps:
            result.errors.append(
                f"{test.test_id} does not contain test steps."
            )

        if not test.expected_result.strip():
            result.errors.append(
                f"{test.test_id} has no final expected result."
            )

        if test.category.value == "performance":
            if test.automation_suitability.value == "yes":
                result.warnings.append(
                    f"{test.test_id}: Selenium should not be the "
                    "primary performance-testing tool."
                )

        if test.category.value == "security":
            if test.automation_suitability.value == "yes":
                result.warnings.append(
                    f"{test.test_id}: confirm whether Selenium only "
                    "checks the UI symptom rather than the vulnerability."
                )

    return result