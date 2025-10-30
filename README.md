# 🧪 Lab 5 – Static Code Analysis  

**Name:** Swathi D 
**Batch:** PESU RR 2023-27 
**Repository Name:** `PES1UG23AM329_LAB5`  

---

## 🎯 Objective
To enhance the **quality, security, and readability** of the provided Python code (`inventory_system.py`) using static analysis tools — **Pylint**, **Flake8**, and **Bandit** — and to apply corrections based on their findings.

---

## 📂 Files in This Repository

| File Name | Description |
|------------|-------------|
| `inventory_system.py` | Original unrefined source code provided for the lab |
| `clean_inventory_system.py` | Cleaned and improved version of the inventory system |
| `pylint_report.txt` | Report generated using Pylint (code quality and logic) |
| `flake8_report.txt` | Report generated using Flake8 (PEP8 style checks) |
| `bandit_report.txt` | Report generated using Bandit (security analysis) |
| `README.md` | Documentation with issue table, reflection, and commands |

---

## 🧹 Known Issues and Fixes

| Issue | Type | Line(s) | Description | Fix Applied |
|--------|-------|----------|--------------|--------------|
| Mutable default argument | Bug | 12 | Used `logs=[]` which shares memory across function calls | Changed default to `None` and initialized inside the function |
| Bare `except:` | Logic flaw | 27 | Suppressed all exceptions silently | Replaced with specific `KeyError` handling |
| Missing input validation | Logic flaw | Multiple | Functions accepted wrong data types | Added type checks using `isinstance()` |
| Insecure use of `eval()` | Security flaw | 73 | Dangerous code execution | Removed completely |
| Missing logging configuration | Maintainability | 6 | No structured logging | Added `logging.basicConfig()` with format and level |
| Unused open handles | Resource leak | 34, 42 | Files opened without `with` block | Replaced with `with open()` context manager |
| Inconsistent naming | Style | Multiple | Mixed camelCase and snake_case | Converted all functions to snake_case |
| Hard-coded prints | Style | Multiple | Unformatted and inconsistent output | Replaced with f-strings and proper logging |

---

## ⚙️ Steps to Run Static Analysis

### 🧩 1️⃣ Install Required Tools
```bash
python -m pip install pylint flake8 bandit
python -m pylint --version
python -m flake8 --version
python -m bandit --version

python -m pylint clean_inventory_system.py > pylint_report.txt
python -m flake8 clean_inventory_system.py > flake8_report.txt
python -m bandit -r clean_inventory_system.py > bandit_report.txt



---

✅ **Next Step:**  
- Paste this file directly into your GitHub repo (`SRN_LAB5/README.md`)  
- Commit it with:  
  ```bash
  git add README.md
  git commit -m "Added final Lab 5 README"
  git push origin main

