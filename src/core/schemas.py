"""Pydantic/Data classes for Knowledge Base objects.

Defines the structure of:
- Observations
- Hypotheses
- Principles
- Conflicts
"""

from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Observation:
    """A raw observation from external sources or inference."""
    id: str
    content: str
    source: str
    timestamp: str

@dataclass
class Hypothesis:
    """A testable hypothesis formed from observations."""
    id: str
    content: str
    derived_from: List[str]  # Observation IDs
    status: str  # 'pending', 'supported', 'refuted'

@dataclass
class Principle:
    """A promoted hypothesis backed by justification."""
    id: str
    content: str
    justification: str
    supporting_evidence: List[str]
    axiomatic: bool = False

@dataclass
class Conflict:
    """A detected contradiction or conflict in the KB."""
    id: str
    entities: List[str]  # IDs of conflicting items
    description: str
    resolution: Optional[str] = None
