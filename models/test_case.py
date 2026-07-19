from enum import Enum
from typing import List, Optional

from pydantic import BaseModel, Field


class TestCategory(str, Enum):
    FUNCTIONAL = "functional"
    NEGATIVE = "negative"
    VALIDATION = "validation"
    SECURITY = "security"
    PERFORMANCE = "performance"
    ACCESSIBILITY = "accessibility"
    USABILITY = "usability"
    COMPATIBILITY = "compatibility"
    RECOVERY = "recovery"


class AutomationSuitability(str, Enum):
    YES = "yes"
    NO = "no"
    PARTIAL = "partial"


class TestStep(BaseModel):
    step_number: int
    action: str
    expected_result: str


class TestCase(BaseModel):
    test_id: str
    story_id: str
    title: str
    objective: str
    category: TestCategory
    technique: str
    priority: str
    risk: str
    preconditions: List[str] = Field(default_factory=list)
    test_data: dict = Field(default_factory=dict)
    steps: List[TestStep]
    expected_result: str
    automation_suitability: AutomationSuitability
    automation_reason: str
    security_notes: Optional[str] = None


class TestSuite(BaseModel):
    story_id: str
    assumptions: List[str] = Field(default_factory=list)
    missing_requirements: List[str] = Field(default_factory=list)
    coverage_summary: dict
    test_cases: List[TestCase]