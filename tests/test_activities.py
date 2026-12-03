def test_list_activities_returns_details_and_participants(client):
    response = client.get("/activities")

    assert response.status_code == 200
    data = response.json()
    assert set(data) == {"Test Club", "Other Club"}
    assert data["Test Club"] == {
        "description": "Practice chess",
        "schedule": "Fridays",
        "max_participants": 4,
        "participants": ["student+club@example.com", "other@example.com"],
    }


def test_signup_adds_participant_to_activity(client):
    email = "new@example.com"

    response = client.post("/activities/Test%20Club/signup", params={"email": email})

    assert response.status_code == 200
    assert email in client.get("/activities").json()["Test Club"]["participants"]


def test_duplicate_signup_does_not_add_another_registration(client):
    email = "student+club@example.com"

    response = client.post("/activities/Test%20Club/signup", params={"email": email})

    assert response.status_code == 400
    assert response.json() == {"detail": "Student already signed up for this activity"}
    assert client.get("/activities").json()["Test Club"]["participants"].count(email) == 1


def test_signup_for_unknown_activity_returns_not_found(client):
    response = client.post("/activities/Missing/signup", params={"email": "new@example.com"})

    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}
