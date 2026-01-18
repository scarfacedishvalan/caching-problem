import time
import pytest
from service import UserProfileService
from models import User

def test_get_user_caches_result():
    service = UserProfileService(cache_ttl=0.5)
    user1 = service.get_user(1)
    t0 = time.time()
    user2 = service.get_user(1)
    t1 = time.time()
    # Second call should be fast (from cache)
    assert user1 == user2
    assert (t1 - t0) < 0.05

def test_cache_expires():
    service = UserProfileService(cache_ttl=0.3)
    user1 = service.get_user(2)
    time.sleep(0.35)
    user2 = service.get_user(2)
    # Should fetch from repo again (simulate slow)
    assert user1 == user2
    # Should not be the same object (should not be mutated)
    assert user1 is not user2

def test_update_user_invalidates_cache():
    service = UserProfileService(cache_ttl=1.0)
    user1 = service.get_user(1)
    service.update_user(1, name="Alicia")
    user2 = service.get_user(1)
    assert user2.name == "Alicia"
    assert user1.name != user2.name


def test_state_mutation_bug():
    service = UserProfileService(cache_ttl=1.0)
    user1 = service.get_user(2)
    user1.data["role"] = "admin"
    user2 = service.get_user(2)
    # Should not mutate the underlying repo
    assert service.repo.get_user(2).data["role"] == "user"
