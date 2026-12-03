# E-Commerce Website Testing

## Project Overview
This project focuses on testing the e-commerce website SauceDemo using Python and Playwright.

The goal is to verify key e-commerce workflows, including login, shopping cart operations, and checkout.

## Tools and Technologies
- Python
- Playwright
- Visual Studio Code
- SauceDemo (Demo Website)

## Test Scenarios
1. Login with valid credentials.
2. Verify successful login.
3. Add a product to the shopping cart.
4. Verify the cart quantity.
5. Verify the product in the cart.
6. Remove the product and verify the cart is empty.
7. Add the product again.
8. Complete the checkout information.
9. Verify the order overview.
10. Verify the checkout confirmation.

## Automated Test Scripts

### 1. E-Commerce Workflow
File: test_ecommerce.py

Tests login, adding and removing products from the cart, and completing checkout.

### 2. Negative Login Test
File: test_login_negative.py

Verifies that the application rejects an incorrect password and displays the expected error message.

## Test Evidence
A screenshot of the successful checkout is included as `checkout-success.png`.

## How to Run
1. Install Python.
2. Install Playwright:
   `python -m pip install playwright`
3. Install Chromium:
   `python -m playwright install chromium`
4. Run the test:
   python test_ecommerce.py

## Project Status
The main automated e-commerce workflow has been executed successfully.