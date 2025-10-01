
from pages.sign_up_page import SignUpPage
from scripts.generate_test_email import generateTestEmail
from config import BASE_URL 


def test_fill_all_fields_and_sign_up(page):
 
    page.goto(f"{BASE_URL}auth/sign-up") 
 
    sign_up_page = SignUpPage(page)

    sign_up_page.fill_first_name("John")
    sign_up_page.fill_last_name("Doe")
    sign_up_page.fill_company_name("Acme Corp")
    sign_up_page.select_industry("Distributor")
    sign_up_page.fill_email(generateTestEmail(prefix="user", domain="example.com"))
    sign_up_page.select_country('+1')
    sign_up_page.fill_phone("2015553344")
    sign_up_page.fill_password("ValidPassword123")

    sign_up_page.click_sign_up_button()

    page.wait_for_url(f"{BASE_URL}dashboard", timeout=10000)
    assert page.url == f"{BASE_URL}dashboard"


def test_sign_up_with_empty_fields(page):
    page.goto(f"{BASE_URL}auth/sign-up")

    sign_up_page = SignUpPage(page)
    sign_up_page.click_sign_up_button()
    
    page.wait_for_timeout(200)
    assert page.url == f"{BASE_URL}auth/sign-up"

    # Assert each specific field shows a validation message near the field
    form_controls = [
        ("firstName", "First Name"),
        ("lastName", "Last Name"),
        ("companyName", "Company Name"),
        ("email", "Email"),
        ("password", "Password"),
    ]

    for control_name, label in form_controls:
        msg = page.locator(f"app-input[formcontrolname='{control_name}'] .__error app-validation-message").first
        assert msg.is_visible(), f"Validation message not visible for {label}"
