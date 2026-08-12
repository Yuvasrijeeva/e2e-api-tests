Playwright + Python API test project (e2e-api-tests)

Test case: POST To Create/Register User Account
API URL: https://automationexercise.com/api/createAccount

Files:
- requirements.txt - Python dependencies
- pytest.ini - pytest configuration
- tests/test_create_account.py - test using Playwright's APIRequestContext
- .github/workflows/ci.yml - GitHub Actions workflow to run tests

Quickstart (local):
1. Create a virtual environment and activate it:
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1   # PowerShell

2. Install dependencies:
   python -m pip install -r requirements.txt

3. Install Playwright browsers (required):
   python -m playwright install --with-deps

4. Run tests:
   pytest

CI: A GitHub Actions workflow is included at .github/workflows/ci.yml which installs Python, dependencies, Playwright browsers and runs pytest.

Notes:
- The test uses Playwright's APIRequestContext to call the API.
- The test prefers sending a JSON body (json=payload). If the server rejects JSON (returns a 400 indicating missing POST params), the test will retry using form-style data (data=payload).
