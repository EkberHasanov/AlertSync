from typing import List
from types.training_data_type import TrainingDataType
from data_schema import incident

training_data: List[TrainingDataType] = \
[
    {
            'features': extract_relationship_features(alert1, alert2),  # type: ignore
            'similarity_score': relationships[f"{alert1.id}-{alert2.id}"],  # type:ignore
            'same_ticket': True,
            'reasoning': incident['root_cause']
    }
]
