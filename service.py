from typing import Optional
import copy
from models import User
from cache import Cache
from repository import UserRepository

class UserProfileService:
    def __init__(self, cache_ttl: float = 1.0):
        self.cache = Cache()
        self.repo = UserRepository()
        self.cache_ttl = cache_ttl

    def get_user(self, user_id: int) -> Optional[User]:
        user = self.cache.get(user_id)
        if user is not None:
            return copy.deepcopy(user)
        user = self.repo.get_user(user_id)
        if user is not None:
            # Cache a detached copy to avoid caller mutation.
            self.cache.set(user_id, copy.deepcopy(user), ttl=self.cache_ttl)
            return copy.deepcopy(user)
        return None

    def update_user(self, user_id: int, name: Optional[str] = None, email: Optional[str] = None, data: Optional[dict] = None):
        user = self.repo.get_user(user_id)
        if not user:
            return None
        if name is not None:
            user.name = name
        if email is not None:
            user.email = email
        if data is not None:
            if user.data is None:
                user.data = {}
            user.data.update(data)
        self.repo.update_user(user)
        # Bug: Cache invalidation is missing or incorrect
        self.cache.invalidate(user_id)
        return copy.deepcopy(user)
