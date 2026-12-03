from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://saucedemo.com")
    page.locator("#user-name").fill("standard_user") 
    page.locator("#password").fill("wrong_sauce")
    page.locator("#login-button").click()
    assert "Username and password do not match any user in this service" in page.locator("[data-test='error']").inner_text()
    print("Negative login test passed!")
    page.wait_for_timeout(5000)
    browser.close()