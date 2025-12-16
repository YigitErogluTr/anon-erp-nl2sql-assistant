from app.schema.introspect import introspect_schema
import time

class SchemaCache:
    def __init__(self, ttl_seconds: int = 3600):
        self.ttl = ttl_seconds
        self._cached = None
        self._ts = 0.0

    def get_or_load(self):
        now = time.time()
        if self._cached is None or (now - self._ts) > self.ttl:
            self._cached = introspect_schema()
            self._ts = now
        return self._cached
