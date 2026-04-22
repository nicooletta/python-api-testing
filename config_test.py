import os
import uuid
import pytest
import requests

BASE_URL = "https://favqs.com/api"
API_KEY = os.environ.get("FAVQS_API_KEY")
TEST_PASSWORD = os.environ.get("TEST_USER_PASSWORD", "Test@1234!")

if not API_KEY:
    raise EnvironmentError(
        "FAVQS_API_KEY environment variable is not set. "
        "Get your API key at https://favqs.com/api_keys and set it before running tests."
    )


def api_headers(user_token=None):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f'Token token="{API_KEY}"',
    }
    if user_token:
        headers["User-Token"] = user_token
    return headers


def make_unique_login():
    return "tuser_" + uuid.uuid4().hex[:10]


def make_unique_email(login):
    return f"{login}@example.com"


@pytest.fixture
def create_user():
    login = make_unique_login()
    email = make_unique_email(login)
    password = TEST_PASSWORD

    # Create the user
    resp = requests.post(
        f"{BASE_URL}/users",
        json={"user": {"login": login, "email": email, "password": password}},
        headers=api_headers(),
    )
    assert resp.status_code == 200, f"User creation failed: {resp.status_code} {resp.text}"

    # Start a session to obtain a User-Token
    session_resp = requests.post(
        f"{BASE_URL}/session",
        json={"user": {"login": login, "password": password}},
        headers=api_headers(),
    )
    assert session_resp.status_code == 200, (
        f"Session creation failed: {session_resp.status_code} {session_resp.text}"
    )
    user_token = session_resp.json()["User-Token"]
    assert user_token, "No User-Token received in session response"

    yield login, email, password, user_token

    # Teardown: destroy the session (no delete-user endpoint available)
    requests.delete(f"{BASE_URL}/session", headers=api_headers(user_token))
