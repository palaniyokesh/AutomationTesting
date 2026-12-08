# 🍔 Food Ordering Website Automation Using Selenium

## 📌 Project Overview

This project focuses on automating the food ordering process on a web application using **Python and Selenium WebDriver**.

The automation script simulates real-world user interactions, starting from login and continuing through food selection, quantity management, cart navigation, and UPI payment button interaction.

The project follows the **Page Object Model (POM)** design pattern to maintain clean, reusable, and organized automation code.

## 🎯 Project Objectives

- Automate the food ordering workflow.
- Understand browser automation using Selenium WebDriver.
- Implement the Page Object Model (POM).
- Practice locating web elements using different locators.
- Handle dynamic web elements using explicit waits.
- Reduce repetitive manual testing activities.

## 🚀 Features

### 1. Login Automation
- Automatically navigates to the login page.
- Enters email and password.
- Clicks the login button.

### 2. Menu Automation
- Opens the food menu.
- Searches for specific food items.
- Selects the required food quantity.
- Adds food items to the cart.

### 3. Cart Automation
- Opens the floating cart.
- Clicks the UPI payment button.
- Handles the browser confirmation alert.

### 4. Browser Automation
- Launches Google Chrome.
- Opens the food ordering website.
- Maximizes the browser window.
- Closes the browser after execution.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Selenium | Browser automation |
| Chrome WebDriver | Browser control |
| WebDriverWait | Explicit waiting |
| Expected Conditions | Handling dynamic elements |
| XPath | Locating web elements |
| CSS Class / ID | Element identification |

## 📂 Project Structure

```text
FoodAutomation/
│
├── pages/
│   ├── login_page.py
│   ├── menu_page.py
│   └── cart_page.py
│
├── utils/
│   └── driver.py
│
├── tests/
│   └── test_order_food.py
│
└── README.md
```

### Folder Description

**pages/**

Contains individual Python classes for different website pages.

- `login_page.py` – Handles login operations.
- `menu_page.py` – Handles menu navigation, food search, quantity selection, and ordering.
- `cart_page.py` – Handles cart navigation and payment button interaction.

**utils/**

- `driver.py` – Initializes Chrome WebDriver and opens the food ordering website.

**tests/**

- `test_order_food.py` – Executes the complete automated food ordering workflow.

## 🧪 Automated Test Scenario

The following workflow is automated:

1. Launch the Chrome browser.
2. Open the food ordering website.
3. Navigate to the login page.
4. Enter login credentials.
5. Click the login button.
6. Navigate to the food menu.
7. Search for Chicken Biryani.
8. Increase the food quantity.
9. Add the selected food item to the cart.
10. Open the floating cart.
11. Click the UPI payment button.
12. Accept the confirmation alert.
13. Close the browser.

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.x
- Google Chrome
- Visual Studio Code (or any Python IDE)

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd FoodAutomation
```

### Step 3: Install Selenium

```bash
pip install selenium
```

### Step 4: Start the Web Application

Make sure your food ordering website is running locally at:

```text
http://127.0.0.1:5000/home
```

### Step 5: Run the Automation Script

```bash
python tests/test_order_food.py
```

**Note:** Configure your login credentials securely using environment variables before running the test. Do not upload passwords or other secrets to GitHub.

## 🧠 Concepts Practiced

- Selenium WebDriver
- Page Object Model (POM)
- Browser automation
- Explicit waits
- Element locators
- Web element interactions
- Alert handling
- Python classes and functions
- Automation workflow design

## 🔮 Future Improvements

- Integrate PyTest for structured test execution.
- Add assertions to validate expected results.
- Generate automated test reports.
- Implement screenshot capture for failed tests.
- Add data-driven testing.
- Improve exception handling.
- Integrate the project with CI/CD tools.

## 👨‍💻 Author

**Palaniyokesh D**

Computer Science and Engineering

GitHub: https://github.com/palaniyokesh

---

⭐ If you find this project interesting, feel free to explore the repository!
