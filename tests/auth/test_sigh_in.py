import os
from pages.sigh_in_page import SignInPage
from config import BASE_URL


def test_sign_in_positive_when_creds_present(page):
    # Using provided static credentials
    email = "phorhulenko@test.qa"
    password = "12345678"

    page.goto(f"{BASE_URL}auth/sign-in")

    sign_in_page = SignInPage(page)
    sign_in_page.fill_email(email)
    sign_in_page.fill_password(password)
    sign_in_page.click_sign_in_button()

    page.wait_for_url(f"{BASE_URL}dashboard", timeout=10000)
    assert page.url == f"{BASE_URL}dashboard"


def test_sign_in_with_empty_fields_shows_validation(page):
    page.goto(f"{BASE_URL}auth/sign-in")

    sign_in_page = SignInPage(page)
    sign_in_page.click_sign_in_button()

    page.wait_for_timeout(200)
    assert page.url == f"{BASE_URL}auth/sign-in"

    # Assert validation messages for Email and Password
    email_msg = page.locator("app-input[formcontrolname='email'] .__error app-validation-message").first
    password_msg = page.locator("app-input[formcontrolname='password'] .__error app-validation-message").first
    assert email_msg.is_visible(), "Validation message not visible for Email"
    assert password_msg.is_visible(), "Validation message not visible for Password"
