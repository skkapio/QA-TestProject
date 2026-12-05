# Signup Automation Practice

## Project Overview
This project focuses on practicing web form automation and basic validation testing using Python and Playwright.

The application under test is the Authorized Partner registration page. Testing covers the registration form and the email verification interface.

## Tools and Technologies
- Python
- Playwright
- Chromium
- Visual Studio Code

### Registration Form
- Filling all six registration fields
- Verifying entered field values
- Submitting registration details
- Checking the email verification prompt

### Email Verification Interface
- Verifying OTP input visibility
- Verifying Verify Code button visibility
- Checking the Resend Code option
- Testing empty OTP submission
- Checking the six-character input limit

## Test Execution

Install Playwright
Install Chromium

Run the automation script:
python test_signup.py


## Test Results
- Total test checks: 7
- Passed: 7
- Failed: 0

## Limitations
- Testing is limited to the registration form and email verification interface.
- Actual email verification and account creation were not completed.
- No confirmed defects were identified in the executed checks.

## Disclaimer
This is an independent practice project for learning web automation and software testing.