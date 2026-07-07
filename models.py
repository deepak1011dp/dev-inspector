from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass
class Bench:
    name: str
    path: Path


@dataclass
class Site:
    name: str
    path: Path
    database: Optional[str]
    bench: Bench


@dataclass
class Database:
    name: str
    size_mb: float