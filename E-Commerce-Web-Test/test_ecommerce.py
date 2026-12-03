print("Starting the test")
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://saucedemo.com")
    print("Website opened successfully")
    print("Page title is: ", page.title())

    username = page.locator("#user-name")
    username.fill("standard_user")

    password = page.locator("#password")
    password.fill("secret_sauce")  

    login_button = page.locator("#login-button")
    login_button.click()

    print("After login:",page.url)
    assert "inventory.html" in page.url
    page.locator("#add-to-cart-sauce-labs-backpack").click()
    cart_badge = page.locator(".shopping_cart_badge")
    assert cart_badge.inner_text() == "1"
    page.locator(".shopping_cart_link").click()
    assert "cart.html" in page.url
    assert page.locator(".inventory_item_name").inner_text() == "Sauce Labs Backpack"
    page.get_by_role("button", name="Remove").click()
    assert page.locator(".shopping_cart_badge").count() == 0
    page.locator("#continue-shopping").click()
    page.locator("#add-to-cart-sauce-labs-backpack").click()
    page.locator(".shopping_cart_link").click()
    page.locator("#checkout").click()
    page.locator("#first-name").fill("Raju")
    page.locator("#last-name").fill("Dhakal") 
    page.locator("#postal-code").fill("12345")
    page.locator("#continue").click()
    assert "checkout-step-two.html" in page.url
    assert page.locator(".inventory_item_name").inner_text() == "Sauce Labs Backpack"
    page.locator("#finish").click()
    assert page.locator(".complete-header").inner_text() == "Thank you for your order!"

    page.wait_for_timeout(5000)
    browser.close()