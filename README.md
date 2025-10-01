# Automated tests for RepMove's app

## 📂 Project Structure

- scripts/ — reusable utilities (e.g. data generation)
- tests/ — automation tests
  - auth/
    - test_sign_up.py — sign up flow
    - test_sigh_in.py — sign in flow
  - config.py — loads .env and selects BASE_URL
  - conftest.py — pytest fixtures (browser, context, page)
- pages/ — Page Objects for tests
  - sign_up_page.py — Page Object for Sign Up page
  - sigh_in_page.py — Page Object for Sign In page
- .env — environment variables (DEV / STAGING / PROD)
- requirements.txt — project dependencies
- README.md — project documentation

## ✅ Requirements

- Python 3.11+ (tested with 3.12)
- PowerShell (Windows) or Bash (macOS/Linux)

## 🛠 Quickstart (Windows PowerShell)

Run the following from the repo root (`RepMove-test-task`):

```powershell
# 1) Create and activate virtual environment
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip

# 2) Install Python dependencies
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
# python-dotenv is included in requirements.txt

# 3) Install Playwright browsers
.\.venv\Scripts\python.exe -m playwright install

# 4) (Optional) Create .env and set base URLs
# Example values — adjust if needed
# BASE_URL_DEV=https://dev-repmove-enterprise.web.app
# BASE_URL_STAGING=https://staging-repmove-enterprise.web.app
# BASE_URL_PROD=https://app.repmove.com

# 5) Run tests (headless)
.\.venv\Scripts\python.exe -m pytest -vv
```

## ▶ Run in UI (headed) mode in Google Chrome

```powershell
# Ensure Chrome browser support is installed
.\.venv\Scripts\python.exe -m playwright install chrome

# Run tests with visible browser window (Chrome via Chromium channel)
.\.venv\Scripts\python.exe -m pytest -vv --headed --browser chromium --browser-channel=chrome
```

### Interactive debugging (with Playwright Inspector / DevTools)

```powershell
$env:PWDEBUG=1; .\.venv\Scripts\python.exe -m pytest -vv --browser chromium --browser-channel=chrome
```

## 💡 Useful run examples

```powershell
# Run a specific file
.\.venv\Scripts\python.exe -m pytest tests\auth\test_sign_up.py -vv

# Filter by keyword
.\.venv\Scripts\python.exe -m pytest -k sign -vv
```

## 🔧 macOS / Linux (Bash) quickstart

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
# python-dotenv is included in requirements.txt
python -m playwright install
python -m pytest -vv

# UI mode in Chrome
python -m playwright install chrome
python -m pytest -vv --headed --browser chromium --browser-channel=chrome

# Debug
PWDEBUG=1 python -m pytest -vv --browser chromium --browser-channel=chrome
```

## 🔍 Notes

- Project uses Page Object Model (POM) for maintainability (`pages/`).
- Shared fixtures (`page`, `browser`) live in `tests/conftest.py`.
- Base URL is managed via `.env` read by `tests/config.py` (requires `python-dotenv`).
- If Playwright times out on selectors, consider running headed/with `PWDEBUG=1` to verify selectors and page load states.
