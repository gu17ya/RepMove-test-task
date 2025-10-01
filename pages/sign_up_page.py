
class SignUpPage:
    FIRST_NAME_INPUT = "input[name='firstName']"
    LAST_NAME_INPUT = "input[name='lastName']"
    COMPANY_NAME_INPUT = "input[name='companyName']"
    INDUSTRY_SELECT = "ng-select[formcontrolname='industry']"
    EMAIL_INPUT = "input[name='email']"
    PHONE_INPUT = "input[name='phone']"
    PASSWORD_INPUT = "input[name='password']"
    SIGNUP_BUTTON = "button[type='submit']"

    def __init__(self, page):
        self.page = page

    def fill_first_name(self, first_name):
        self.page.fill(self.FIRST_NAME_INPUT, first_name)
    
    def fill_last_name(self, last_name):
        self.page.fill(self.LAST_NAME_INPUT, last_name)

    def fill_company_name(self, company_name):
        self.page.fill(self.COMPANY_NAME_INPUT, company_name)
    
    def select_industry(self, industry):
        self.page.locator(self.INDUSTRY_SELECT).select_option(label=industry)

    def fill_email(self, email):
        self.page.fill(self.EMAIL_INPUT, email)
    
    def fill_phone(self, phone):
        self.page.fill(self.PHONE_INPUT, phone)
    
    def fill_password(self, password):
        self.page.fill(self.PASSWORD_INPUT, password)
    
    def click_sign_up_button(self):
        self.page.click(self.SIGNUP_BUTTON)
    

