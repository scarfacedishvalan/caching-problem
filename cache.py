import time
from typing import Any, Dict, Optional

class CacheEntry:
    def __init__(self, value: Any, ttl: Optional[float]):
        self.value = value
        self.expiry = (time.time() + ttl) if ttl is not None else None

class Cache:
    def __init__(self):
        self._store: Dict[Any, CacheEntry] = {}

    def set(self, key: Any, value: Any, ttl: Optional[float] = None):
        self._store[key] = CacheEntry(value, ttl)

    def get(self, key: Any) -> Optional[Any]:
        entry = self._store.get(key)
        if entry is None:
            return None
        if entry.expiry and entry.expiry < time.time():
            # Bug: expired entries are not removed from the store
            del self._store[key]
            return None
        return entry.value

    def invalidate(self, key: Any):
        if key in self._store:
            del self._store[key]

    def clear(self):
        self._store.clear()
