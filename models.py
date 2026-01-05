# models.py
from pydantic import BaseModel, Field
from typing import Optional
import time


class KVItem(BaseModel):
    key: str
    value: str
    ts: float = Field(default_factory=lambda: time.time()) # LWW timestamp
    origin: str # node_id of writer


class WriteRequest(BaseModel):
    key: str
    value: str
    ts: Optional[float] = None # client can pass for idempotency


class ReadResponse(BaseModel):
    key: str
    value: Optional[str]
    ts: Optional[float]
    origin: Optional[str]
    found: bool = False