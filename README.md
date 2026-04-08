# DevOps Experiment 9 & 10

## Selenium Automation Testing using Python and JavaScript

---

## Overview

This repository demonstrates automated testing using **Selenium WebDriver**. It includes:

* A **JavaScript-based web application** (HTML + JS)
* Automated testing using **Python Selenium**
* Multiple test cases covering arithmetic operations and edge cases

This experiment helps students understand **end-to-end browser automation and UI testing**.

---

## Objectives

* Understand the basics of **Selenium WebDriver**
* Automate browser interactions using Python
* Test a JavaScript-based web application
* Perform validation of UI outputs
* Handle edge cases like invalid input and divide-by-zero

---

##  Project Structure

```
DevOps_Experiment9_10/
│
├── js_automation_app.html      # JavaScript Web Application
├── selenium_full_test.py       # Selenium Test Script
├── selenium_env/               # Virtual Environment (not pushed to GitHub)
├── README.md                   # Project Documentation
```

---

##  Prerequisites

Make sure the following are installed:

* Python 3.10+
* Google Chrome Browser
* Git
* (Optional) Node.js

---

## Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Miraaqib786/DevOps_Experiment9_10.git
cd DevOps_Experiment9_10
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv selenium_env
```

Activate:

```bash
# Windows
selenium_env\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install selenium webdriver-manager
```

---

## ▶️ Running the Experiment

Run the Selenium test script:

```bash
python selenium_full_test.py
```

---

## Test Scenarios Covered

| Test Case      | Description        | Expected Result        |
| -------------- | ------------------ | ---------------------- |
| Addition       | Adds two numbers   | Correct sum            |
| Subtraction    | Subtracts numbers  | Correct difference     |
| Multiplication | Multiplies numbers | Correct product        |
| Division       | Divides numbers    | Correct quotient       |
| Divide by Zero | Error handling     | Displays error message |

---

## JavaScript Application Features

* Input validation
* Arithmetic operations:

  * Addition
  * Subtraction
  * Multiplication
  * Division
* Error handling (invalid input, divide by zero)
* Clean UI for automation testing

---

## Key Concepts Learned

* Selenium WebDriver setup
* Element identification using `By.ID`
* Sending inputs using `send_keys()`
* Handling button clicks
* Extracting and validating UI data
* Writing reusable test functions

---

## Common Issues & Fixes

| Issue                      | Solution                         |
| -------------------------- | -------------------------------- |
| ChromeDriver error         | Use `webdriver-manager`          |
| Import errors              | Activate virtual environment     |
| Path issues                | Check Python & pip configuration |
| Permission denied (GitHub) | Use correct credentials / SSH    |

---

## Future Enhancements

* Integrate with **pytest framework**
* Generate **HTML test reports**
* Dockerize the application
* Deploy using **Kubernetes**
* CI/CD integration with GitHub Actions or Jenkins

---

## Educational Value

This experiment is ideal for:

* DevOps labs
* Software testing courses
* Beginners learning automation testing

---

## Conclusion

This project demonstrates how Selenium can be used to automate browser testing for a JavaScript-based web application. It provides a strong foundation for advanced automation frameworks and DevOps practices.

---

## Author

**Aaqib Rashid Mir**
Assistant Professor | Guru Nanak Institutions Technical Campus - Hyderabad

---
