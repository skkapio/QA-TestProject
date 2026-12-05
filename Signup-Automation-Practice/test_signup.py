from playwright.sync_api import sync_playwright

def test_signup_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://authorized-partner.vercel.app/register?step=setup")

        first_name_input = page.locator('input[name="firstName"]')
        last_name_input = page.locator('input[name="lastName"]')
        email_input = page.locator('input[name="email"]')
        phone_input = page.locator('input[name="phoneNumber"]')
        password_input = page.locator('input[name="password"]')
        confirm_password_input = page.locator('input[name="confirmPassword"]')

        first_name_input.fill("Test")
        last_name_input.fill("User")
        email_input.fill("testuser123@example.com")
        phone_input.fill("9861119847")
        password_input.fill("TestPassword123!")
        confirm_password_input.fill("TestPassword123!")

        assert first_name_input.input_value() == "Test"
        assert last_name_input.input_value() == "User"
        assert email_input.input_value() == "testuser123@example.com"
        assert phone_input.input_value() == "9861119847"
        assert password_input.input_value() == "TestPassword123!"
        assert confirm_password_input.input_value() == "TestPassword123!"
        print("PASS: All six fields filled and verified.")

        page.get_by_role("button", name="Next").click()
        page.wait_for_timeout(2000) 

        assert "verification code" in page.locator("body").inner_text().lower()
        print("PASS: Registration details accepted and verification prompt displayed.")
        print("Current URL", page.url)
        print("Current Page title", page.title())

        otp_input = page.locator("input").filter(visible=True)
        verify_button = page.get_by_role("button", name="Verify Code")
        resend_text = page.get_by_text("Resend Code", exact=False)

        assert otp_input.count() == 1
        assert verify_button.is_visible()
        assert resend_text.is_visible()

        print("PASS: OTP input is visible.")
        print("PASS: Verify Code button is visible.")
        print("PASS: Resend Code option is displayed.")

        verify_button.click()
        page.wait_for_timeout(1000)

        error_message = page.get_by_text("Please Enter Valid Code!", exact=True)
        assert error_message.is_visible()
        print("PASS: Empty OTP submission displays validation error.")

        print("After clicking Verify Code without OTP:")
        print(page.locator("body").inner_text())

        print("Visible buttons:")
        print(page.get_by_role("button").all_text_contents())

        print("Visible page text:")
        print(page.locator("body").inner_text())
        print("OTP field attributes:")
        print(otp_input.first.evaluate("""el => ({
        type: el.type,
        maxLength: el.maxLength,
        placeholder: el.placeholder,
        inputMode: el.inputMode
        })"""))
        otp_input.fill("12345678")
        assert len(otp_input.input_value()) == 6
        
        print("PASS: OTP field restricts input to six characters.")

        browser.close()

test_signup_page()