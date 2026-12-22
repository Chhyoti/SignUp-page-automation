
import time

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.terms_page import TermsPage
from pages.signup_page import SignupPage
from pages.otp_page import OtpPage

from utils.email_reader import get_gmail_service, get_latest_otp


def test_signup_navigation(page):

    #  Open website
    page.goto("https://authorized-partner.vercel.app/")

    #  Navigate to signup
    home_page = HomePage(page)
    home_page.click_login()
    page.wait_for_url("**/login")

    login_page = LoginPage(page)
    login_page.click_signup()
    page.wait_for_url("**/register")

    # Accept terms and conditions
    terms_page = TermsPage(page)
    terms_page.accept_terms()
    terms_page.click_continue()
    page.wait_for_url("**/register?step=setup")

    # Fill signup form
    signup_page = SignupPage(page)

    signup_page.enter_first_name("QA")
    signup_page.enter_last_name("Tester")
    signup_page.enter_email("chhyotsherpa9+test2@gmail.com")
    signup_page.enter_phone("9800900000")
    signup_page.enter_password("TestPassword123!")
    signup_page.enter_confirm_password("TestPassword123!")

    #  Connect to Gmail
    gmail_service = get_gmail_service()

    # Record time before requesting OTP
    after_timestamp = time.time()

    #  Submit signup form
    signup_page.click_next()

    # Wait briefly for the page to respond
    page.wait_for_timeout(2000)

    # Inspect what happened
    print("CURRENT URL:", page.url)
    print("PAGE CONTENT:", page.locator("body").inner_text())

    return

    #  Enter OTP
    otp_page = OtpPage(page)
    otp_page.enter_otp(otp)
    otp_page.click_verify()

    #  Verify account creation
    otp_page.verify_account_created()
