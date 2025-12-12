### Environmental Risk Calculator – Playwright Test Suite

This repository contains an automated end-to-end/UI test suite for validating an Environmental Risk Assessment web application.

The tests are written in Python, use Playwright’s synchronous API, and are executed via Pytest.
The scenarios are derived from a formal test plan that verifies the UI’s ability to compute environmental risk values based on the following factors:

- CO₂ Emissions
- Proximity to protected areas
- Recycling efficiency
- Hazardous waste handling

The application recalculates risk automatically whenever a factor changes, so the tests interact directly with UI radio buttons and verify the results displayed.

# Tech Stack

- Python 3.11+
- Playwright (sync API)
- pytest
- pytest-playwright

### Installation

Clone the repository

`git clone https://github.com/<your-username>/<repo-name>.git`
`cd <repo-name>`

Install dependencies

`pip install pytest playwright pytest-playwright`

And then install the Playwright browsers
`playwright install`

### How the Tests Work

#### Login reuse (module-scoped)

The conftest.py file logs in once per module, creating a persistent browser context.
All tests reuse the same authenticated session.
The test_environment_risk.py has all UI test scenarios

### To run the test

If you want to run the test in headed mode, the default browser is chromium
`pytest --headed`
