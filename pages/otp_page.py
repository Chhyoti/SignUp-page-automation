from pages.base_page import BasePage


class OtpPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.otp_input = page.locator(
            'input[data-input-otp="true"]'
        )

        self.verify_button = page.get_by_role(
            "button",
            name="Verify Code"
        )

        self.success_message = page.get_by_text(
            "Account created successfully",
            exact=True
        )

    def enter_otp(self, otp):
        self.otp_input.fill(otp)

    def click_verify(self):
        self.verify_button.click()
        
    def verify_account_created(self):
        from playwright.sync_api import expect

        expect(self.success_message).to_be_visible()