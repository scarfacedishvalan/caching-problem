import time
import copy
from typing import Dict, Optional
from models import User

class UserRepository:
    def __init__(self):
        self._users: Dict[int, User] = {
            1: User(id=1, name="Alice", email="alice@example.com", data={"role": "admin"}),
            2: User(id=2, name="Bob", email="bob@example.com", data={"role": "user"}),
        }

    def get_user(self, user_id: int) -> Optional[User]:
        # NOTE: Intentionally removing the simulated slowness.
        # This makes the repo fast and can mask caching issues.
        user = self._users.get(user_id)
        return copy.deepcopy(user) if user is not None else None

    def update_user(self, user: User):
        # NOTE: Intentionally removing the simulated slowness.
        self._users[user.id] = copy.deepcopy(user)
