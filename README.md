# E-Commerce Automation Testing Framework

## Project Overview

This project is an automated testing framework developed for testing core functionalities of an e-commerce web application using Selenium WebDriver with Python. The framework automates major user workflows including login, add-to-cart, and checkout processes.

The project follows basic automation testing practices and generates HTML test reports for execution analysis.

---

## Features

- Automated Login Testing
- Add to Cart Automation
- Checkout Flow Testing
- HTML Test Reports
- Screenshot Capture on Failure
- Cross Browser Automation Support
- Functional UI Testing
- Assertion-Based Validation

---

## Tech Stack

- Python
- Selenium WebDriver
- Pytest
- Pytest HTML Reports
- VS Code
- Git & GitHub

---

## Website Used for Testing

Website:
https://www.saucedemo.com/

Test Credentials:

Username:
```text
standard_user
```

Password:
```text
secret_sauce
```

---

## Project Structure

```text
ecommerce-automation-testing/
│
├── tests/
│   ├── test_login.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── screenshots/
│
├── reports/
│
├── requirements.txt
│
└── README.md
```

---

## Test Cases Covered

### Login Test
- Verify successful login using valid credentials
- Validate inventory page redirection

### Add to Cart Test
- Add product to shopping cart
- Verify product added successfully

### Checkout Test
- Complete checkout workflow
- Validate successful order placement

---

## Installation & Setup

### Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Navigate to Project Folder

```bash
cd ecommerce-automation-testing
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Test Cases

### Run Single Test

```bash
pytest tests/test_login.py -v
```

### Run All Tests

```bash
pytest tests/ -v
```

---

## Generate HTML Report

```bash
pytest tests/ --html=reports/report.html
```

Open generated report:

```text
reports/report.html
```

---

## Screenshot on Failure

Screenshots are automatically captured during test failure and stored inside:

```text
screenshots/
```

---

## Sample Assertions Used

```python
assert "inventory" in driver.current_url
```

```python
assert product == "Sauce Labs Backpack"
```

---

## Future Improvements

- Page Object Model (POM)
- Data Driven Testing
- Parallel Test Execution
- Jenkins CI/CD Integration
- Docker Integration
- Cross Browser Testing
- Allure Reporting
- Headless Browser Execution
