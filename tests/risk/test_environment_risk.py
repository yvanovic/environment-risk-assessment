"""Tests for the environmental risk calculator page."""

import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(autouse=True)
def go_to_environment_page(logged_in_page: Page):
    """Navigate to the environment risk calculator page before each test."""
    logged_in_page.goto("https://risk-calculator-qa-assignment.lovable.app")
    yield


def select_radio(page: Page, factor: str, value: str):
    """Helper to click the correct radio button in the impact risk calculator."""
    if factor == "emissions":
        if value == "low":
            page.locator("#emissions label", has_text="Low").click()
        elif value == "medium":
            page.locator("#emissions label", has_text="medium").click()
        elif value == "high":
            page.locator("#emissions label", has_text="high").click()
    elif factor == "proximity":
        if value == "low":
            page.locator("#proximity label", has_text="Low").click()
        elif value == "medium":
            page.locator("#proximity label", has_text="medium").click()
        elif value == "high":
            page.locator("#proximity label", has_text="high").click()
    elif factor == "recycling":
        if value == "low":
            page.locator("#recycling label", has_text="LowHigh Risk").click()
        elif value == "medium":
            page.locator("#recycling label", has_text="medium").click()
        elif value == "high":
            page.locator("#recycling label", has_text="HighNo Risk").click()


def set_inputs(page: Page, emissions, proximity, recycling, hazardous):
    """Set all input values for the environment risk calculator."""
    select_radio(page, "emissions", emissions)
    select_radio(page, "proximity", proximity)
    select_radio(page, "recycling", recycling)

    if hazardous:
        page.locator(
            "div.space-y-3 span.font-medium",
            has_text="Yes",
        ).click()
    else:
        page.locator("div.space-y-3 span.font-medium", has_text="No").click()


# Test cases for environmental risk calculator


def test_environment_risk_minimum(logged_in_page: Page):
    """Test minimum environmental risk scenario with low inputs and no hazardous waste."""
    set_inputs(
        logged_in_page,
        emissions="low",
        proximity="low",
        recycling="low",
        hazardous=False,
    )
    expect(logged_in_page.locator("div.absolute span.text-risk-low")).to_have_text(
        "0.0%"
    )


def test_environment_risk_maximum(logged_in_page: Page):
    """Test maximum environmental risk scenario."""
    set_inputs(
        logged_in_page,
        emissions="high",
        proximity="high",
        recycling="high",
        hazardous=True,
    )
    expect(logged_in_page.locator("div.absolute span.text-destructive")).to_have_text(
        "100.0%"
    )


def test_environment_risk_moderate(logged_in_page: Page):
    """Test moderate environmental risk scenario with medium inputs and no hazardous waste."""
    set_inputs(
        logged_in_page,
        emissions="medium",
        proximity="medium",
        recycling="medium",
        hazardous=False,
    )
    expect(logged_in_page.locator("div.absolute span.text-risk-medium")).to_have_text(
        "41.25%"
    )


def test_environment_risk_no_hazardous_waste(logged_in_page: Page):
    """Test environmental risk scenario without hazardous waste handling and high risk factors."""
    set_inputs(
        logged_in_page,
        emissions="high",
        proximity="high",
        recycling="low",
        hazardous=False,
    )
    expect(logged_in_page.locator("div.absolute span.text-risk-high")).to_have_text(
        "75.0%"
    )


def test_environment_risk_hazardous_waste_only(logged_in_page: Page):
    """Test environmental risk scenario with only hazardous waste handling."""
    set_inputs(
        logged_in_page,
        emissions="low",
        proximity="low",
        recycling="high",
        hazardous=True,
    )
    expect(logged_in_page.locator("div.absolute span.text-risk-low")).to_have_text(
        "25.0%"
    )
