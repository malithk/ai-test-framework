# AI-Driven Test Automation Framework

An AI-driven test automation framework built using Python, Selenium, Pytest, and Allure Reporting. The framework is designed to automatically analyze user stories, identify test coverage, and generate comprehensive test scenarios using AI agents. It supports functional, negative, validation, security, and non-functional testing approaches while following the Page Object Model (POM) design pattern.

---

## Project Goals

The objective of this framework is to:

* Read user stories from a CSV file.
* Analyze requirements using AI agents.
* Identify all possible test coverage.
* Generate test scenarios automatically.
* Execute Selenium-based automated tests.
* Produce detailed Allure reports.
* Support scalable and maintainable test automation practices.

---

## Technology Stack

| Technology              | Purpose                  |
| ----------------------- | ------------------------ |
| Python                  | Programming Language     |
| Selenium                | Web Automation           |
| Pytest                  | Test Execution Framework |
| Allure Report           | Test Reporting           |
| Ollama                  | Local LLM Integration    |
| Qwen 2.5                | AI Model                 |
| CSV                     | User Story Management    |
| JSON                    | Generated Test Cases     |
| Page Object Model (POM) | Framework Design Pattern |
| Git & GitHub            | Version Control          |

---

## Folder Structure

```text
ai-test-framework/

├── config/
│   ├── config.yaml
│   └── prompts.yaml
│
├── data/
│   ├── user_stories.csv
│   ├── generated_test_cases.json
│   └── test_users.csv
│
├── agents/
│   ├── requirement_agent.py
│   ├── coverage_agent.py
│   ├── critic_agent.py
│   ├── failure_analysis_agent.py
│   └── workflow.py
│
├── models/
│   ├── user_story.py
│   └── test_case.py
│
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   └── dashboard_page.py
│
├── tests/
│   ├── conftest.py
│   ├── test_login.py
│   └── test_generated_login.py
│
├── utils/
│   ├── csv_reader.py
│   ├── json_writer.py
│   ├── logger.py
│   ├── screenshot.py
│   └── retry.py
│
├── reports/
├── screenshots/
├── logs/
│
├── pytest.ini
├── requirements.txt
├── .env.example
└── README.md
```

---

## AI Agent Workflow

The framework uses multiple AI agents to generate intelligent test scenarios.

### Requirement Agent

Responsible for:

* Reading user stories.
* Understanding requirements.
* Extracting business rules.

### Coverage Agent

Responsible for:

* Functional testing.
* Negative testing.
* Validation testing.
* Boundary testing.
* Security testing.
* Non-functional testing.
* Test design techniques.

### Critic Agent

Responsible for:

* Reviewing generated test cases.
* Identifying missing scenarios.
* Improving coverage.

### Failure Analysis Agent

Responsible for:

* Analyzing failed test executions.
* Suggesting possible root causes.
* Providing recommendations.

---

## Supported Test Types

The framework is designed to support:

* Functional Testing
* Negative Testing
* Validation Testing
* Security Testing
* Smoke Testing
* Regression Testing
* Integration Testing
* UI Testing
* Boundary Value Analysis
* Equivalence Partitioning
* Error Guessing
* Exploratory Testing
* Non-Functional Testing
* Performance Testing (Future Enhancement)
* API Testing (Future Enhancement)
* Mobile Testing (Future Enhancement)

---

## Current Test Scenario

The current implementation automates the login functionality of the OrangeHRM demo application.

Application URL:

```text
https://opensource-demo.orangehrmlive.com/
```

Test Coverage:

* Valid Login
* Invalid Username
* Invalid Password
* Invalid Credentials
* Empty Username
* Empty Password
* Empty Username and Password
* Username Case Sensitivity Validation

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/<your-username>/ai-test-framework.git
```

Navigate to the project:

```bash
cd ai-test-framework
```

---

## Create a Virtual Environment

Windows:

```bash
python -m venv .venv
```

Activate:

```bash
.venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Allure

Verify Java installation:

```bash
java --version
```

Verify Allure:

```bash
allure --version
```

---

## Install Ollama

Download:

```text
https://ollama.com/download/windows
```

Verify installation:

```bash
ollama --version
```

Download the AI model:

```bash
ollama pull qwen2.5:7b
```

---

## Running Tests

Execute all tests:

```bash
pytest
```

Run in headed mode:

```bash
pytest --headed
```

Run specific tests:

```bash
pytest tests/test_login.py
```

Verbose mode:

```bash
pytest -v
```

---

## Generate Allure Reports

Generate test results:

```bash
pytest --headed --alluredir=reports/allure-results
```

Generate the HTML report:

```bash
allure generate reports/allure-results --clean -o reports/allure-report
```

Open the report:

```bash
allure open reports/allure-report
```

Or simply:

```bash
allure serve reports/allure-results
```

---

## Page Object Model Design

The framework follows the Page Object Model pattern.

Example:

```text
Login Page
     ↓
Dashboard Page
     ↓
Admin Page
     ↓
PIM Page
     ↓
Leave Page
```

Each page contains:

* Locators
* Actions
* Validations
* Utility methods

Benefits:

* Easy maintenance
* Reusable code
* Improved readability
* Better scalability

---

## Future Enhancements

Planned enhancements include:

* AI-generated Selenium test scripts.
* Dynamic test data generation.
* API automation.
* Mobile automation.
* Performance testing.
* Self-healing locators.
* Failure analysis using LLMs.
* CI/CD pipeline integration.
* Docker support.
* Parallel execution.
* Cross-browser execution.
* AI-powered bug classification.
* Intelligent test prioritization.
* Test case optimization.

---

## Best Practices

* Follow the Page Object Model pattern.
* Keep locators separate from test logic.
* Write reusable methods.
* Maintain proper assertions.
* Use Allure reporting for test execution results.
* Follow clean coding standards.
* Keep user stories and generated test cases version controlled.

---

## Contribution

Contributions and suggestions are always welcome. Feel free to fork the repository and submit pull requests for improvements or new features.

---

## Author

**Malith Chanakya Karunathilake**

* Software Quality Assurance Engineer
* Automation Test Engineer
* ISTQB Certified Tester Foundation Level (CTFL)

GitHub:

```text
https://github.com/malithk
```

---

## License

This project is intended for educational and portfolio purposes. Feel free to use and enhance it for learning and research.
