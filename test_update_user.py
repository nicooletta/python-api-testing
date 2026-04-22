import requests
from config_test import BASE_URL, api_headers, make_unique_login, make_unique_email, create_user


def test_update_user_fields_match(create_user):
    """
    Test that a user's login and email can be updated successfully.
    
    Creates a user, updates both login and email fields, then verifies
    that the changes are reflected when retrieving the user.
    """
    login, _email, _password, user_token = create_user

    new_login = make_unique_login()
    new_email = make_unique_email(new_login)

    # Update login and email
    update_resp = requests.put(
        f"{BASE_URL}/users/{login}",
        json={"user": {"login": new_login, "email": new_email}},
        headers=api_headers(user_token),
    )
    assert update_resp.status_code == 200, (
        f"Update user failed: {update_resp.status_code} {update_resp.text}"
    )

    # Verify updated fields
    get_resp = requests.get(
        f"{BASE_URL}/users/{new_login}",
        headers=api_headers(user_token),
    )
    assert get_resp.status_code == 200, (
        f"Get updated user failed: {get_resp.status_code} {get_resp.text}"
    )
    data = get_resp.json()
    assert data["login"] == new_login, f"Expected login '{new_login}', got '{data['login']}'"
    assert data["account_details"]["email"] == new_email, f"Expected email '{new_email}', got '{data['account_details']['email']}'"