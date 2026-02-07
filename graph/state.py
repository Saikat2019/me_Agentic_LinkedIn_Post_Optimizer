from typing import TypedDict, Literal, List, Dict, Any, Optional, Annotated
from operator import add

class LinkedInPostState(TypedDict):
    topic: str
    intent: Literal[
        "TECH_THOUGHT_LEADERSHIP",
        "PROOF_OF_WORK",
    ]
    communication_style: Literal[
        "ENGINEERING_DIRECT",
        "VIRAL_ENGINEER",
        "STORY_DRIVEN",
    ]

    draft_post: str 
    review_feedback: str
    quality_score: int

    scores: Dict[str, int]

    frozen_focus_factors: List[str]
    active_focus_factors: List[str]
    focus_graduation_threshold: int

    iteration_count: int
    max_iteration: int

    history: List[Dict[str, Any]]
    review_feedback_history: Annotated[List[str], add]
    iteration_focus_history: Annotated[List[Dict[str, Any]], add]
    best_iteration: Optional[Dict[str, Any]]
    change_summary: Optional[str]
    run_metrics: Dict[str, Any]