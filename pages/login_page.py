
from pages.base_page import BasePage


class LoginPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.signup_link = page.get_by_role(
            "link",
            name="Sign Up"
        )

    def click_signup(self):
        self.signup_link.click()
