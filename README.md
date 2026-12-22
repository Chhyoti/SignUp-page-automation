# Signup Flow Automation

## Project Overview

This project automates the signup process of the Authorized Partner web application using **Python, Playwright, and Pytest**.

The automation follows the Page Object Model (POM) design pattern to keep test cases organized, reusable, and maintainable.

## Technologies Used

- Python
- Playwright
- Pytest
- Gmail API
- Python-dotenv

## Automated Test Flow

1. Navigate to the application.
2. Open the login page.
3. Navigate to the signup page.
4. Accept the terms and conditions.
5. Fill in the registration form.
6. Retrieve the OTP through Gmail API.
7. Enter and verify the OTP.
8. Validate successful account creation.

## Project Structure

- `tests/` – Test cases and test execution.
- `pages/` – Page Object Model classes and page interactions.
- `utils/` – Gmail authentication and OTP retrieval utilities.
- `conftest.py` – Shared Pytest fixtures.
- `pytest.ini` – Pytest configuration.
- `requirements.txt` – Project dependencies.

## Current Status

The signup navigation and registration form automation are implemented. Gmail API integration has been developed for OTP retrieval, but actual OTP email delivery is still being investigated.

## Running the Tests

Install dependencies:

```bash
pip install -r requirements.txt
```

Install the Playwright browser:

```bash
python -m playwright install chromium
```

Run the test:

```bash
python -m pytest -v -s tests/test_example.py
```

## Purpose

The purpose of this project is to gain practical experience in web application test automation, reusable test architecture, browser interaction, and email-based OTP verification.