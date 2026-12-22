
from pages.base_page import BasePage


class TermsPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.terms_checkbox = page.get_by_role("checkbox")

        self.continue_button = page.get_by_role(
            "button",
            name="Continue"
        )

    def accept_terms(self):

        if self.terms_checkbox.get_attribute("aria-checked") != "true":
            self.terms_checkbox.click()

    def click_continue(self):
        self.continue_button.click()
