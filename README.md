# Website Automation Testing Tool

Automated web testing tool using Python & Selenium that tests login flows,
form validation, and navigation on SauceDemo — with full pass/fail reporting via pytest.

## Tech Stack
- Python 3.11
- Selenium
- pytest
- WebDriver Manager

## Project Structure
website_automation/
├── conftest.py
├── pages/
│   ├── login_page.py
│   └── inventory_page.py
├── tests/
│   ├── test_login.py
│   └── test_navigation.py
└── utils/
└── driver_setup.py

## Tests Included
- Valid login test
- Invalid password detection
- Locked out user detection  
- Empty credentials validation
- Products page load verification
- Add item to cart
- Cart navigation

## How to Run
1. Clone the repo
2. Create virtual environment
3. Install dependencies
4. Run tests

```cmd
git clone https://github.com/SatwikVoonna/website-automation-testing.git
cd website-automation-testing
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pytest tests/ -v -s
```

## Test Results
7/7 tests passing ✅
