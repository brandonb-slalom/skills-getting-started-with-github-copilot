import pytest


def test_unregister_removes_only_the_selected_registration(client):
    email = "student+club@example.com"

    response = client.delete("/activities/Test%20Club/participants", params={"email": email})

    assert response.status_code == 200
    updated = client.get("/activities").json()
    assert updated["Test Club"]["participants"] == ["other@example.com"]
    assert updated["Other Club"]["participants"] == [email]


def test_participant_can_sign_up_again_after_unregistering(client):
    params = {"email": "student+club@example.com"}
    client.delete("/activities/Test%20Club/participants", params=params).raise_for_status()

    response = client.post("/activities/Test%20Club/signup", params=params)

    assert response.status_code == 200
    assert params["email"] in client.get("/activities").json()["Test Club"]["participants"]


@pytest.mark.parametrize(
    ("name", "detail"),
    [("Missing", "Activity not found"), ("Test%20Club", "Participant not found")],
)
def test_unregister_reports_missing_activity_or_participant(client, name, detail):
    response = client.delete(f"/activities/{name}/participants", params={"email": "student@example.com"})

    assert response.status_code == 404
    assert response.json() == {"detail": detail}
