import time
import requests


def test_create_account():
    url = "https://automationexercise.com/api/createAccount"
    ts = int(time.time())
    payload = {
        "name": "Test User",
        "email": f"testuser{ts}@example.com",
        "password": "Password123!",
        "title": "Mr",
        "birth_date": "1",
        "birth_month": "January",
        "birth_year": "1990",
        "firstname": "Test",
        "lastname": "User",
        "company": "Acme",
        "address1": "123 Main St",
        "address2": "Suite 4",
        "country": "Canada",
        "zipcode": "12345",
        "state": "State",
        "city": "City",
        "mobile_number": "1234567890",
    }

    # Prefer JSON body (application/json). If the server rejects JSON (missing params), retry with form-style data.
    r = requests.post(url, json=payload)
    try:
        body = r.json()
    except Exception:
        body = {}

    # If server responds with a 400 and indicates missing POST params, retry using form data
    if r.status_code != 201 and isinstance(body, dict) and body.get("responseCode") == 400 and "missing" in body.get("message", "").lower():
        r = requests.post(url, data=payload)
        try:
            body = r.json()
        except Exception:
            body = {}

    ok = r.status_code == 201 or (isinstance(body, dict) and body.get("responseCode") == 201)
    assert ok, f"Expected HTTP 201 or responseCode 201 in body, got status {r.status_code} and body {body}"

    msg = body.get("message") if isinstance(body, dict) else None
    if msg:
        assert msg == "User created!", f"Unexpected message: {msg}"
    else:
        assert "User created!" in r.text, f"Response body does not contain expected message. Body: {r.text}"
