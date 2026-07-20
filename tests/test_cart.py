from playwright.sync_api import Page, expect

def test_add_to_cart(page: Page):
    # 1. Login first
    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    # 2. Add product to cart
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()

    # 3. Cart badge count assertion (Check if count is 1)
    cart_badge = page.locator(".shopping_cart_badge")
    expect(cart_badge).to_have_text("1")