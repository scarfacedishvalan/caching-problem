from dataclasses import dataclass, field
from typing import Dict

@dataclass
class User:
    id: int
    name: str
    email: str
    data: Dict[str, str] = field(default_factory=dict)
