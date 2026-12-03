# Test Execution Report

## Project
E-Commerce Website Testing

## Application Under Test
SauceDemo (https://www.saucedemo.com/)

## Testing Tool
Python + Playwright

## Test Execution Results

| ID | Test Scenario | Expected Result | Status |

| TC01 | Login with valid credentials | User logs in successfully | PASS |
| TC02 | Verify successful login | Inventory page is displayed | PASS |
| TC03 | Add product to cart | Cart badge shows 1 | PASS |
| TC04 | Verify cart contents | Correct product is displayed | PASS |
| TC05 | Remove product | Cart becomes empty | PASS |
| TC06 | Add product again | Product is added successfully | PASS |
| TC07 | Submit checkout information | Order overview is displayed | PASS |
| TC08 | Verify order overview | Correct product is displayed | PASS |
| TC09 | Finish checkout | Confirmation message is displayed | PASS |
| TC10 | Login with incorrect password | Error message is displayed | PASS |
## Summary

- Total test scenarios: 9
- Passed: 9
- Failed: 0

## Overall Result
All listed test scenarios passed during execution.