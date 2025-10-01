Automated tests for RepMove's app

## 📂 Project Structure

scripts/ # reusable utilities (e.g. data generation, API helpers)
tests/ #automation tests 
    auth/
        test_sign_in.py # login test cases
    config.py       # loads .env and selects BASE_URL
    conftest.py # pytest fixtures (browser, context, page)
pages/ Page Objects for tests
    login_page.py # Page Object for Login page
.gitignore    
.env            # environment variables (DEV / STAGING / PROD)
requirements.txt # project dependencies
README.md # project documentation

## 🛠 Setup Instructions

1. Clone the repository:

   ```bash
   git clone https://github.com/gu17ya/RepMove-test-task.git
   cd <repo-folder>


2. Create a virtual environment:

    python -m venv venv
    source venv/bin/activate   # Linux/Mac
    venv\Scripts\activate      # Windows

3. Install dependencies:
    pip install -r requirements.txt
    playwright install


4. Configure environment:
Edit .env and set base URLs:

# Development
BASE_URL_DEV=http://dev-repmove-enterprise.web.app/

# Staging
BASE_URL_STAGING=http://staging-repmove-enterprise.web.app/

# Production
BASE_URL_PROD=https://app.repmove.com/

By default, tests run against DEV.
To override, set environment variable before running tests:


## ▶ Running Tests 

# Run all tests:

pytest

# Run only one test, for examle login test:

pytest tests/auth/test_sign_in.py

# Run tests by keyword (e.g. all with "login" in the name):

pytest -k login

# Run tests with more detailed output:

pytest -v

# Run tests in non-headless mode (see browser window):

pytest --headed


📌 Page Object Example
'''
class LoginPage:
    def __init__(self, page):
        self.page = page
        self.email_input = "input[name='email']"
        self.password_input = "input[name='password']"
        self.login_button = "button:has-text('Sign In')"
        self.error_message = ".error-message"

     def goto(self):
        from config import BASE_URL
        self.page.goto(BASE_URL)

    def login(self, email, password):
        self.page.fill(self.email_input, email)
        self.page.fill(self.password_input, password)
        self.page.click(self.login_button)

    def get_error_message(self):
        return self.page.text_content(self.error_message)
'''

🔍 Notes

'''
Page Object Model (POM) is used for better maintainability.
Shared fixtures (page, browser) are located in conftest.py.
Base URL is now managed via .env and config.py.
'''
