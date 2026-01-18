# User Profile Service Debugging Challenge

This project simulates a small user profile service with in-memory caching and a slow data source. The codebase is split into several modules:

- `models.py`: User model definition
- `cache.py`: In-memory cache with TTL
- `repository.py`: Simulated slow data source
- `service.py`: Business logic for fetching and updating user profiles
- `tests/`: Pytest-based test suite

## Your Task

The system contains several subtle logical bugs related to caching, TTL, invalidation, and state management. Your goal is to identify and fix these bugs so that all tests pass. Fixes should be localized—no redesigns or major refactoring required.

Run the tests with:

```
pytest
```

Good luck debugging!
