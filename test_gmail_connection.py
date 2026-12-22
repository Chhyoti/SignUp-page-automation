
from utils.email_reader import get_gmail_service


def test_gmail_connection():

    service = get_gmail_service()

    profile = service.users().getProfile(
        userId="me"
    ).execute()

    print("Gmail connection successful!")
    print("Email:", profile["emailAddress"])
