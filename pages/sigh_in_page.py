import re

class SignInPage:
    EMAIL_INPUT = "input[name='email']"
    PASSWORD_INPUT = "input[name='password']"
    SIGNIN_BUTTON = "button[type='submit']"

    def __init__(self, page):
        self.page = page

    def _focus_and_type_by_label(self, label_text: str, value: str) -> None:
        container = self.page.locator("div", has_text=re.compile(fr"^{label_text}$"))
        container.first.click()
        self.page.keyboard.press("Control+A")
        self.page.keyboard.press("Backspace")
        self.page.keyboard.type(value)

    def fill_email(self, email: str) -> None:
        self._focus_and_type_by_label("Email", email)

    def fill_password(self, password: str) -> None:
        self._focus_and_type_by_label("Password", password)

    def click_sign_in_button(self) -> None:
        btn = self.page.locator(self.SIGNIN_BUTTON)
        btn.scroll_into_view_if_needed()
        btn.wait_for(state="visible", timeout=5000)
        try:
            self.page.wait_for_function(
                "selector => !document.querySelector(selector)?.disabled",
                self.SIGNIN_BUTTON,
                timeout=5000,
            )
        except Exception:
            pass
        btn.click()