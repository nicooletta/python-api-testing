import requests
from config_test import BASE_URL, api_headers, create_user


def test_create_user_fields_match(create_user):
    login, email, _password, user_token = create_user

    resp = requests.get(
        f"{BASE_URL}/users/{login}",
        headers=api_headers(user_token),
    )

    assert resp.status_code == 200, f"Get user failed: {resp.status_code} {resp.text}"
    data = resp.json()
    assert data["login"] == login, f"Expected login '{login}', got '{data['login']}'"
    assert data["account_details"]["email"] == email, f"Expected email '{email}', got '{data['account_details']['email']}'"