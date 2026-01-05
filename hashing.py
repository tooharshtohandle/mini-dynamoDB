# hashing.py
from typing import List, Tuple
import bisect
import xxhash


class HashRing:
    def __init__(self, nodes: List[str], replicas: int = 100):
        self.replicas = replicas
        self.ring: List[Tuple[int, str]] = [] # (hash, node_id)
        for n in nodes:
            for r in range(replicas):
                h = self._hash(f"{n}:{r}")
                self.ring.append((h, n))
        self.ring.sort(key=lambda x: x[0])
        self._points = [h for (h, _) in self.ring]


    def _hash(self, key: str) -> int:
        return xxhash.xxh64(key).intdigest()


    def primary(self, key: str) -> str:
        h = self._hash(key)
        idx = bisect.bisect_left(self._points, h)
        if idx == len(self.ring):
            idx = 0
        return self.ring[idx][1]


    def preference_list(self, key: str, n: int) -> List[str]:
        """Return n distinct node_ids clockwise from key hash."""
        h = self._hash(key)
        idx = bisect.bisect_left(self._points, h)
        if idx == len(self.ring):
            idx = 0
        out, seen = [], set()
        i = idx
        while len(out) < n and len(out) < len(self.ring):
            node = self.ring[i][1]
            if node not in seen:
                out.append(node)
                seen.add(node)
            i = (i + 1) % len(self.ring)
        return out