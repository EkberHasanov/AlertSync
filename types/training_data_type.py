from typing import TypedDict, Dict

class TrainingDataType(TypedDict):
    features: Dict[str, bool]
    similarity_score: float
    same_ticket: bool
    reasoning: str
