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
        time.sleep(0.2)  # Simulate slow data source
        user = self._users.get(user_id)
        return copy.deepcopy(user) if user is not None else None

    def update_user(self, user: User):
        time.sleep(0.1)
        self._users[user.id] = copy.deepcopy(user)
