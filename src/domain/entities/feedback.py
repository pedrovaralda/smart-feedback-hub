from dataclasses import dataclass
from typing import Optional

@dataclass
class FeedbackItem:
    raw_content: str
    anonymized_content: Optional[str] = None
    sentiment: Optional[str] = None
    executive_summary: Optional[str] = None