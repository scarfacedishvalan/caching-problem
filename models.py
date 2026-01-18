from dataclasses import dataclass
from typing import Dict

@dataclass
class User:
    id: int
    name: str
    email: str
    data: Dict[str, str] = None
