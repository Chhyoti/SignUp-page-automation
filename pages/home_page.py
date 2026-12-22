
from pages.base_page import BasePage


class HomePage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.login_link = page.get_by_role(
            "link",
            name="Login"
        )

    def click_login(self):
        self.login_link.click()
