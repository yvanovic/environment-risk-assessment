import re
import time

import pytest
from playwright.sync_api import Browser, Page, expect

BASE_URL = "https://risk-calculator-qa-assignment.lovable.app"


@pytest.fixture(scope="module")
def logged_in_page(browser: Browser) -> Page:
    """Login once and reuse the authenticated page for this module."""
    context = browser.new_context()
    page = context.new_page()
    page.goto(f"{BASE_URL}/login")
    page.locator("#email").fill("test@gmail.com")
    page.locator("#password").fill("test")
    page.get_by_role("button", name="Sign in").click()
    time.sleep(2)  # wait for navigation
    expect(page).to_have_title(re.compile("Environmental Impact Risk Calculator"))

    yield page

    context.close()
