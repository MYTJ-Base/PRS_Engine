from pydantic import BaseModel, Field
from typing import List, Optional, Union
from datetime import datetime
from enum import Enum

# --- Enums ---

class ClaimType(str, Enum):
    DEFINITION = "DEFINITION"
    PRACTICE = "PRACTICE"
    HISTORICAL_FACT = "HISTORICAL_FACT"
    CAUSAL_CLAIM = "CAUSAL_CLAIM"
    COMPARISON = "COMPARISON"
    CONTRADICTION = "CONTRADICTION"

class Scope(str, Enum):
    UNIVERSAL = "UNIVERSAL"
    REGIONAL = "REGIONAL"
    CULTURAL_GROUP = "CULTURAL_GROUP"
    INDIVIDUAL = "INDIVIDUAL"

class Period(str, Enum):
    TRADITIONAL = "traditional"
    CONTEMPORARY = "contemporary"
    HISTORICAL = "historical"
    UNKNOWN = "unknown"

class SourceType(str, Enum):
    ACADEMIC = "ACADEMIC"
    KEMET = "KEMET"
    BOOK = "BOOK"
    USER = "USER"
    WEB = "WEB"

class ConfidenceLevel(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"

class EntityStatus(str, Enum):
    CONFIRMED = "CONFIRMED"
    PENDING = "PENDING"

# --- Components ---

class CanonicalEntity(BaseModel):
    id: str
    label: str
    domain: str
    description: str
    aliases: List[str] = []
    status: EntityStatus = EntityStatus.PENDING

class Specificity(BaseModel):
    scope: Scope
    location: Optional[str] = None
    period: Period = Period.UNKNOWN

class Source(BaseModel):
    author: str
    title: str
    year: Optional[str] = None
    url: Optional[str] = None
    type: SourceType

class Observation(BaseModel):
    id: str
    domain: str
    subject_id: str  # References CanonicalEntity.id
    fact: str
    claim_type: ClaimType
    specificity: Specificity
    source: Source
    frequency: int = 1
    surprise: float = 0.0
    confidence_in_extraction: ConfidenceLevel
    timestamp: datetime = Field(default_factory=datetime.now)

class TestRecord(BaseModel):
    source_id: str
    outcome: str # CONFIRMED | FAILED | PARTIAL
    notes: Optional[str] = None

class Hypothesis(BaseModel):
    id: str
    level: str # 2a | 2b | 2c
    trigger: str
    predicted_consequence: str
    mechanism_candidate: str
    domain: str
    scope: List[str]
    falsification: str
    test_record: List[TestRecord] = []
    lineage: List[str] = [] # List of Observation IDs
    confidence_score: float = 0.0
    created_at: datetime = Field(default_factory=datetime.now)
    last_tested: Optional[datetime] = None

class Principle(Hypothesis):
    mechanism: str # Confirmed mechanism

class Conflict(BaseModel):
    id: str
    participant_ids: List[str] # IDs of Hypotheses/Principles
    description: str
    resolved: bool = False
    resolution_principle_id: Optional[str] = None

class KnowledgeBase(BaseModel):
    domain_vocabulary: dict[str, List[CanonicalEntity]] = {}
    observations: List[Observation] = []
    hypotheses: List[Hypothesis] = []
    principles: List[Principle] = []
    conflicts: List[Conflict] = []
