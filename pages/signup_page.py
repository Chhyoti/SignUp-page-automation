
from pages.base_page import BasePage


class SignupPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        # Signup form locators
        self.first_name_input = page.get_by_placeholder(
            "Enter Your First Name"
        )

        self.last_name_input = page.get_by_placeholder(
            "Enter Your Last Name"
        )

        self.email_input = page.get_by_placeholder(
            "Enter Your Email Address"
        )

        self.phone_input = page.get_by_placeholder(
            "00-00000000"
        )

        self.password_input = page.locator(
            'input[name="password"]'
        )

        self.confirm_password_input = page.locator(
            'input[name="confirmPassword"]'
        )

        self.next_button = page.get_by_role(
            "button",
            name="Next"
        )

    # Signup form actions
    def enter_first_name(self, first_name):
        self.first_name_input.fill(first_name)

    def enter_last_name(self, last_name):
        self.last_name_input.fill(last_name)

    def enter_email(self, email):
        self.email_input.fill(email)

    def enter_phone(self, phone):
        self.phone_input.fill(phone)

    def enter_password(self, password):
        self.password_input.fill(password)

    def enter_confirm_password(self, confirm_password):
        self.confirm_password_input.fill(confirm_password)

    def click_next(self):
        self.next_button.click()
