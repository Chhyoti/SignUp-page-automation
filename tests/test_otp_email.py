import time

from utils.email_reader import get_gmail_service, get_latest_otp


def test_get_new_otp_from_gmail():

    service = get_gmail_service()

    after_timestamp = time.time()

    print("Waiting for a new OTP email...")

    otp = get_latest_otp(service, after_timestamp)

    assert len(otp) == 6
    assert otp.isdigit()

    print("New OTP retrieved successfully!")