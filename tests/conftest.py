from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture
def client():
    test_activities = {
        "Test Club": {
            "description": "Practice chess",
            "schedule": "Fridays",
            "max_participants": 4,
            "participants": ["student+club@example.com", "other@example.com"],
        },
        "Other Club": {
            "description": "Practice drawing",
            "schedule": "Mondays",
            "max_participants": 6,
            "participants": ["student+club@example.com"],
        },
    }

    with patch.dict(activities, test_activities, clear=True), TestClient(app) as test_client:
        yield test_client
