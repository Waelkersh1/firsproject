from datetime import datetime
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect


@pytest.mark.sanity
def test_checkout_flow(page: Page) -> None:
    """Full checkout flow test"""

    page.goto("https://www.saucedemo.com/")

    # Login
    page.locator("[data-test=\"username\"]").fill("standard_user")
    page.locator("[data-test=\"password\"]").fill("secret_sauce")
    page.locator("[data-test=\"login-button\"]").click()

    # Add to cart
    page.locator("[data-test=\"add-to-cart-sauce-labs-backpack\"]").click()
    page.locator("[data-test=\"shopping-cart-link\"]").click()

    # Checkout
    page.locator("[data-test=\"checkout\"]").click()
    page.locator("[data-test=\"firstName\"]").fill("wael")
    page.locator("[data-test=\"lastName\"]").fill("kersh")
    page.locator("[data-test=\"postalCode\"]").fill("45545")
    page.locator("[data-test=\"continue\"]").click()
    page.locator("[data-test=\"finish\"]").click()

    # Assertion
    complete_msg = page.locator("[data-test=\"complete-header\"]")
    expect(complete_msg).to_have_text("Thank you for your order!")

    # Screenshot
    img_dir = Path(__file__).parent.parent / "img"
    img_dir.mkdir(exist_ok=True)

    file_name = f"checkout_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    page.screenshot(path=str(img_dir / file_name), full_page=True)

    # Logout
    page.locator("[data-test=\"back-to-products\"]").click()
    page.get_by_role("button", name="Open Menu").click()
    page.locator("[data-test=\"logout-sidebar-link\"]").click()


@pytest.mark.sanity
def test_invalid_login(page: Page) -> None:
    """Invalid login test"""

    page.goto("https://www.saucedemo.com/")

    # Login with invalid credentials
    page.locator("[data-test=\"username\"]").fill("invalid_user")
    page.locator("[data-test=\"password\"]").fill("invalid_password")
    page.locator("[data-test=\"login-button\"]").click()

    # Assertion
    error_msg = page.locator("[data-test=\"error\"]")
    expect(error_msg).to_have_text("Epic sadface: Username and password do not match any user in this service")

    # Screenshot
    img_dir = Path(__file__).parent.parent / "img"
    img_dir.mkdir(exist_ok=True)

    file_name = f"invalid_login_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    page.screenshot(path=str(img_dir / file_name), full_page=True)


@pytest.mark.sanity
def test_valid_login(page: Page) -> None:
    """Valid login test"""

    page.goto("https://www.saucedemo.com/")

    # Login with valid credentials
    page.locator("[data-test=\"username\"]").fill("standard_user")
    page.locator("[data-test=\"password\"]").fill("secret_sauce")
    page.locator("[data-test=\"login-button\"]").click()

    # Assertion
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    # Screenshot
    img_dir = Path(__file__).parent.parent / "img"
    img_dir.mkdir(exist_ok=True)

    file_name = f"valid_login_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    page.screenshot(path=str(img_dir / file_name), full_page=True)

    # Logout
    page.get_by_role("button", name="Open Menu").click()
    page.locator("[data-test=\"logout-sidebar-link\"]").click()


@pytest.mark.sanity
def test_logout(page: Page) -> None:
    """Logout test"""

    page.goto("https://www.saucedemo.com/")

    # Login
    page.locator("[data-test=\"username\"]").fill("standard_user")
    page.locator("[data-test=\"password\"]").fill("secret_sauce")
    page.locator("[data-test=\"login-button\"]").click()

    # Logout
    page.get_by_role("button", name="Open Menu").click()
    page.locator("[data-test=\"logout-sidebar-link\"]").click()

    # Assertion
    expect(page).to_have_url("https://www.saucedemo.com/")

    # Screenshot
    img_dir = Path(__file__).parent.parent / "img"
    img_dir.mkdir(exist_ok=True)

    file_name = f"logout_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    page.screenshot(path=str(img_dir / file_name), full_page=True)


@pytest.mark.sanity
def test_add_to_cart(page: Page) -> None:
    """Add to cart test"""

    page.goto("https://www.saucedemo.com/")

    # Login
    page.locator("[data-test=\"username\"]").fill("standard_user")
    page.locator("[data-test=\"password\"]").fill("secret_sauce")
    page.locator("[data-test=\"login-button\"]").click()

    # Add to cart
    page.locator("[data-test=\"add-to-cart-sauce-labs-backpack\"]").click()

    # Go to cart
    page.locator("[data-test=\"shopping-cart-link\"]").click()

    # Assertion
    cart_badge = page.locator("[data-test=\"shopping-cart-badge\"]")
    expect(cart_badge).to_have_text("1")

    # Screenshot
    img_dir = Path(__file__).parent.parent / "img"
    img_dir.mkdir(exist_ok=True)

    file_name = f"add_to_cart_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    page.screenshot(path=str(img_dir / file_name), full_page=True)

    # Logout
    page.get_by_role("button", name="Open Menu").click()
    page.locator("[data-test=\"logout-sidebar-link\"]").click()


@pytest.mark.sanity
def test_remove_from_cart(page: Page) -> None:
    """Remove from cart test"""

    page.goto("https://www.saucedemo.com/")

    # Login
    page.locator("[data-test=\"username\"]").fill("standard_user")
    page.locator("[data-test=\"password\"]").fill("secret_sauce")
    page.locator("[data-test=\"login-button\"]").click()

    # Add to cart
    page.locator("[data-test=\"add-to-cart-sauce-labs-backpack\"]").click()

    # Go to cart
    page.locator("[data-test=\"shopping-cart-link\"]").click()

    # Remove from cart
    page.locator("[data-test=\"remove-sauce-labs-backpack\"]").click()

    # Assertion - cart badge should not be visible
    cart_badge = page.locator("[data-test=\"shopping-cart-badge\"]")
    expect(cart_badge).not_to_be_visible()

    # Screenshot
    img_dir = Path(__file__).parent.parent / "img"
    img_dir.mkdir(exist_ok=True)

    file_name = f"remove_from_cart_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    page.screenshot(path=str(img_dir / file_name), full_page=True)

    # Logout
    page.get_by_role("button", name="Open Menu").click()
    page.locator("[data-test=\"logout-sidebar-link\"]").click()
