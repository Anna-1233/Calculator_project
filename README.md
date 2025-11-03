# Calculator_project

## 📄Description
**A simple Python calculator class** for performing basic mathematical operations for 2 operands: 

- addition ➕ (`sum`)
- subtraction ➖ (`subtrack`)
- multiplication ✖️ (`multiply`)
- division ➗ (`division`)

Includes unit tests written using the built-in `unittest` module and the `pytest` easy-to-use testing framework, with examples of parameterized tests. 


### 🔹 <span style="color:#3498db"> Calculator Class Methods </span> 🔹
| Method | Description | Example |
|------------|-------------|------|
| ➕ `sum()` | Returns the sum of `op1` and `op2` | `2 + 3 → 5` |
| ➖ `subtrack()` | Returns the difference between `op1` and `op2` | `5 - 3 → 2` |
| ✖️ `multiply()` | Returns the product of `op1` and `op2` | `2 * 3 → 6` |
| ➗ `divide()` | Returns the quotient of `op1` divided by `op2` | `6 : 2 → 3`|

---
## ⚙️ Technologiles used

| Tool / Library | Description |
|-------------------------|------|
| ✔️ **Python 3.11+** | Programming language |
| ✔️ **unittest** | Built-in Python testing framework |
| ✔️ **pytest** | Testing framework easy-to-use |
| ✔️ **coverage.py** | Measuring code coverage |

---
## 📂 Project structure



Calculator_project/

- calculator.py # Main Calculator class
- test_calculator_unittest.py # Unit tests using unittest
- test_calculator1.py # Unit tests using pytest (basic)
- test_calculator2.py # Unit tests using pytest (inlc. @pytest.fixture)
- test_calculator3.py # Unit tests using pytest (inlc. @pytest.mark.parametrize)
- htmlcov/ # Folder with coverage reports 
- requirements.txt # Dependencies
- README.md # Project documentation

---
## 🔌Installation
1. Clone the repository:
```bash
git clone https://github.com/Anna-1233/Calculator_project.git

cd Calulator_project
```
2. Install dependencies:
```bash
pip instal -r requirements.txt
```

---
## 🧪 Running tests
1. Run test using `unittest`:
```bash
python -m unittest
```
2. Run test using `pytest`:
```bash
pytest -v
```

---
## ❌ Errors handling
- Invalid number of arguments `→ ValueError: Calculator constructor requires 2 arguments.`
- Non-numeric arguments `→ ValueError: Arguments must be numbers.`
- Division by zero `→ Error: Division by zero not allowed.`

---
## 📝 HTML Test Reports
To generate a HTML report of all tests:
1. Install coverage.py:
```bash
pip install coverage
```
2. Run tests under coverage with:
```bash
coverage run -m pytest
```
3. Generate report 
```bash
coverage report
```
4. Use `coverage html`coverage html to get annotated HTML listings detailing missed lines:
```bash
coverage html
```
5. Open `htmlcov/*.html` in your browser to see a report.
---
## 👩‍💻 Author
**Anna Czopko** \
📧 aczopko@student.agh.edu.pl

