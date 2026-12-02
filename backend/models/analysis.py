from dataclasses import dataclass, field
from typing import Dict, List, Any


@dataclass
class Issue:

    type: str
    severity: str
    description: str


@dataclass
class AnalysisResult:

    exercise: str

    score: float

    # Each result owns its collections; shared mutable defaults would leak
    # metrics or recommendations between separate video analyses.
    metrics: Dict[str, Any] = field(
        default_factory=dict
    )

    issues: List[Issue] = field(
        default_factory=list
    )

    recommendations: List[str] = field(
        default_factory=list
    )

    def to_dict(self):

        # Round into a separate mapping so presentation does not overwrite
        # the original metric precision retained on this result.
        formatted_metrics = {}

        for key, value in self.metrics.items():

            if isinstance(
                value,
                (int, float)
            ):

                formatted_metrics[key] = round(
                    value,
                    1
                )

            else:

                formatted_metrics[key] = value

        return {
            "exercise": self.exercise,

            "score": round(
                self.score,
                1
            ),

            "metrics": formatted_metrics,

            # Convert Issue dataclasses into plain response fields explicitly.
            "issues": [
                {
                    "type": issue.type,
                    "severity": issue.severity,
                    "description": (
                        issue.description
                    )
                }
                for issue in self.issues
            ],

            "recommendations": (
                self.recommendations
            )
        }