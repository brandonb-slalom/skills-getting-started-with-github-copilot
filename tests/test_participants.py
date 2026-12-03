from unittest import TestCase
from unittest.mock import patch

from fastapi.testclient import TestClient

from src.app import activities, app


class UnregisterParticipantTests(TestCase):
    def test_unregister_removes_only_the_selected_registration(self):
        email = "student+club@example.com"
        other_email = "other@example.com"
        registrations = {
            "Test Club": {"participants": [email, other_email]},
            "Other Club": {"participants": [email]},
        }

        with patch.dict(activities, registrations, clear=True), TestClient(app) as client:
            response = client.delete("/activities/Test%20Club/participants", params={"email": email})
            self.assertEqual(response.status_code, 200)

            updated = client.get("/activities").json()
            self.assertEqual(updated["Test Club"]["participants"], [other_email])
            self.assertEqual(updated["Other Club"]["participants"], [email])

            response = client.post("/activities/Test%20Club/signup", params={"email": email})
            self.assertEqual(response.status_code, 200)

    def test_unregister_reports_missing_activity_or_participant(self):
        with patch.dict(activities, {"Test Club": {"participants": []}}, clear=True), TestClient(app) as client:
            for name, detail in [("Missing", "Activity not found"), ("Test%20Club", "Participant not found")]:
                with self.subTest(activity=name):
                    response = client.delete(f"/activities/{name}/participants", params={"email": "student@example.com"})
                    self.assertEqual(response.status_code, 404)
                    self.assertEqual(response.json(), {"detail": detail})
