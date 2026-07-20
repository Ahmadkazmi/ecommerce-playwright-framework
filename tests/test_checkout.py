from playwright.sync_api import Page, expect

def test_checkout_flow(page: Page):
    # 1. Login
    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    # 2. Add product & Go to Cart
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    page.locator(".shopping_cart_link").click()

    # 3. Click Checkout
    page.locator("[data-test='checkout']").click()

    # 4. Fill Details
    page.locator("[data-test='firstName']").fill("Test")
    page.locator("[data-test='lastName']").fill("User")
    page.locator("[data-test='postalCode']").fill("110001")
    page.locator("[data-test='continue']").click()

    # 5. Finish Order
    page.locator("[data-test='finish']").click()

    # 6. Assertion: Check for order success message
    expect(page.locator(".complete-header")).to_have_text("Thank you for your order!")

    #7. For adding Screenshot
    page.screenshot(path="screenshots/checkout_success.png")