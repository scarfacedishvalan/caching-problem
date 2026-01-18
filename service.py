from typing import Optional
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
        if user:
            return user
        user = self.repo.get_user(user_id)
        if user:
            # Bug: Caching the user object directly (may cause state mutation issues)
            self.cache.set(user_id, user, ttl=self.cache_ttl)
        return user

    def update_user(self, user_id: int, name: Optional[str] = None, email: Optional[str] = None, data: Optional[dict] = None):
        user = self.repo.get_user(user_id)
        if not user:
            return None
        if name:
            user.name = name
        if email:
            user.email = email
        if data:
            user.data.update(data)
        self.repo.update_user(user)
        # Bug: Cache invalidation is missing or incorrect
        self.cache.invalidate(user_id)
        return user
