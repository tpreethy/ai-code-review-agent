from typing import Literal

from pydantic import BaseModel, ConfigDict


class ReviewFinding(BaseModel):
    model_config = ConfigDict(extra="forbid")

    severity: Literal["critical", "high", "medium", "low"]
    category: str
    file_path: str
    line: int
    title: str
    description: str
    suggested_fix: str


class ReviewResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    summary: str
    findings: list[ReviewFinding]
