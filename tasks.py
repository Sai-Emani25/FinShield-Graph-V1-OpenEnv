from typing import List, Dict, Any
from models import State

class Task:
    def __init__(self, name: str, difficulty: str, description: str, max_steps: int):
        self.name = name
        self.difficulty = difficulty
        self.description = description
        self.max_steps = max_steps

    def grade(self, final_state: State) -> float:
        """Deterministic grader returning 0.0 to 1.0."""
        raise NotImplementedError

class MuleTriageTask(Task):
    def grade(self, final_state: State) -> float:
        # Easy: Identify a single high-velocity mule
        # Fraud pattern 0 is the mule
        target_mule = final_state.fraud_patterns[0]["nodes"][0]
        if target_mule in final_state.frozen_nodes:
            # Check for false positives
            false_positives = [n for n in final_state.frozen_nodes if n != target_mule]
            penalty = len(false_positives) * 0.1
            return max(0.0, 1.0 - penalty)
        return 0.0

class LayeringDetectionTask(Task):
    def grade(self, final_state: State) -> float:
        # Medium: Trace a peeling chain
        # Fraud pattern 1 is the peeling chain
        chain_nodes = set(final_state.fraud_patterns[1]["nodes"])
        frozen_set = set(final_state.frozen_nodes)
        
        # Must freeze at least the source and 50% of the layer
        if not chain_nodes: return 0.0
        
        intersection = chain_nodes.intersection(frozen_set)
        score = len(intersection) / len(chain_nodes)
        
        # Penalize false positives
        other_frozen = frozen_set - chain_nodes
        penalty = len(other_frozen) * 0.05
        
        return max(0.0, score - penalty)

class TheRingTask(Task):
    def grade(self, final_state: State) -> float:
        # Hard: Map a circular laundering ring
        # Fraud pattern 2 is the ring
        ring_nodes = set(final_state.fraud_patterns[2]["nodes"])
        frozen_set = set(final_state.frozen_nodes)
        
        if not ring_nodes: return 0.0
        
        # Strict requirement: Must freeze ALL nodes in the cycle for full credit
        if ring_nodes.issubset(frozen_set):
            # Check for false positives
            other_frozen = frozen_set - ring_nodes
            penalty = len(other_frozen) * 0.05
            return max(0.0, 1.0 - penalty)
        
        # Partial credit for identifying some nodes
        intersection = ring_nodes.intersection(frozen_set)
        return (len(intersection) / len(ring_nodes)) * 0.5

TASKS = [
    MuleTriageTask(
        name="Surface Triage",
        difficulty="Easy",
        description="Identify and freeze the high-velocity 'mule' account (ID: MULE_001).",
        max_steps=10
    ),
    LayeringDetectionTask(
        name="Peeling Chain Detection",
        difficulty="Medium",
        description="Trace funds from a large deposit split into multiple small transfers. Freeze the source and layers.",
        max_steps=20
    ),
    TheRingTask(
        name="The Ring",
        difficulty="Hard",
        description="Map and freeze a circular laundering ring involving shell companies.",
        max_steps=30
    )
]
