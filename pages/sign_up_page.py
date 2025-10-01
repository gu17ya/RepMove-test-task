import re

class SignUpPage:
    SIGNUP_BUTTON = "button[type='submit']"

    def __init__(self, page):
        self.page = page

    def _focus_and_type_by_label(self, label_text: str, value: str) -> None:
        self.page.locator("div", has_text=re.compile(fr"^{label_text}$")).first.click()
        self.page.keyboard.type(value)

    def _open_dropdown_and_select_by_label(self, label_text: str, option_label: str) -> None:
        self.page.locator("div", has_text=re.compile(fr"^{label_text}$")).first.click()
        self.page.locator(".ng-dropdown-panel [role='option']", has_text=option_label).first.click()

    def fill_first_name(self, first_name):
        self._focus_and_type_by_label("First Name", first_name)

    def fill_last_name(self, last_name):
        self._focus_and_type_by_label("Last Name", last_name)

    def fill_company_name(self, company_name):
        self._focus_and_type_by_label("Company Name", company_name)

    def select_industry(self, industry):
        self._open_dropdown_and_select_by_label("Industry", industry)

    def fill_email(self, email):
        self._focus_and_type_by_label("Email", email)


    def select_country(self, country_label: str) -> None:
        self._open_dropdown_and_select_by_label("Country", country_label)

    def fill_phone(self, phone):
        self._focus_and_type_by_label("Phone", phone)

    def fill_password(self, password):
        self._focus_and_type_by_label("Password", password)

    def click_sign_up_button(self):
        btn = self.page.locator(self.SIGNUP_BUTTON)
        btn.wait_for(state="visible", timeout=5000)
        btn.click()
