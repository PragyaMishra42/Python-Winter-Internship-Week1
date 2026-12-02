# Python Winter Internship — Week 1 Assignment

## Project Overview

This repository contains the completed **Week 1** deliverables for the **Python Winter Internship**, covering Python fundamentals, interactive command-line programming, Google Colab notebook execution, tested output screenshots, and the finalized internship report.

**Live Google Colab Notebook:** [Open in Google Colab](https://colab.research.google.com/drive/1WdEJYbAQcr9mQuKvVOP-fkXpzaZ-bdC6?usp=sharing)

---

## Objectives

### Objective 1: Python Basics (Google Colab)
- Reference the official Python tutorial: [An Informal Introduction to Python](https://docs.python.org/3/tutorial/introduction.html)
- Concise (~100-word) explanation and runnable demonstration of:
  1. **Variables**
  2. **Data Types** (`int`, `float`, `str`, `bool`)
  3. **If-Else Statements**

### Objective 2: Calculator Program (`calculator.py`)
- Prompts the user to enter two numbers and an arithmetic operator (`+`, `-`, `*`, `/`).
- Performs the selected operation and prints a formatted result.
- Validates numeric and operator inputs and displays a clear error message on division by zero (`Error: Division by zero is not allowed.`).

### Objective 3: Student Marks & Grade Program (`student_marks.py`)
- Accepts marks for **5 subjects** (assuming 100 maximum marks per subject, 500 total marks).
- Calculates total marks and overall percentage.
- Assigns a grade (`A`, `B`, `C`, `D`, or `Fail`) using the documented grade boundaries:

| Percentage Range | Grade |
| :--- | :--- |
| `90%` – `100%` | **A** |
| `75%` – `89.99%` | **B** |
| `60%` – `74.99%` | **C** |
| `40%` – `59.99%` | **D** |
| Below `40%` | **Fail** |

### Objective 4: Final Report (`Week1_Internship_Report_Final.docx`)
- A formatted **3-page** Word report containing the internship heading, Python basics summary and official tutorial link, complete source code for both programs, actual tested output screenshots, and the live Google Colab notebook link.

---

## Technologies Used

- **Language:** Python 3 (tested locally on Python 3.11.9)
- **Notebook Environment:** Google Colab / Jupyter Notebook (`.ipynb`, `nbformat` v4)
- **Libraries Used for Deliverables:** `python-docx` (Word report generation), `Pillow` (terminal output screenshot rendering)
- **Version Control:** Git & GitHub

---

## Repository Structure

```text
Python-Winter-Internship-Week1/
├── Python_Internship_Week1.ipynb
├── README.md
├── Week1_Internship_Report.docx
├── Week1_Internship_Report_Final.docx
├── calculator.py
├── student_marks.py
├── .gitignore
└── screenshots/
    ├── calculator_output.png
    └── student_marks_output.png
```

---

## How to Run the Programs Locally

1. Ensure **Python 3.10+** is installed:
   ```bash
   python --version
   ```
2. Clone this repository and navigate into the project folder:
   ```bash
   git clone https://github.com/PragyaMishra42/Python-Winter-Internship-Week1.git
   cd Python-Winter-Internship-Week1
   ```
3. Run the **Calculator Program**:
   ```bash
   python calculator.py
   ```
4. Run the **Student Marks Program**:
   ```bash
   python student_marks.py
   ```

---

## Google Colab Notebook Instructions

- **Direct Google Colab Link:** https://colab.research.google.com/drive/1WdEJYbAQcr9mQuKvVOP-fkXpzaZ-bdC6?usp=sharing

To run the notebook in Google Colab:
1. Open the direct Google Colab link above (or upload `Python_Internship_Week1.ipynb` via **File → Upload notebook** in [Google Colab](https://colab.research.google.com/)).
2. Click **Connect** in the top-right corner to allocate a Python 3 runtime.
3. Execute each cell top-to-bottom using the **Play** button (`Shift + Enter`), providing interactive inputs when prompted by the calculator and student marks cells.

---

## Tested Program Output Screenshots

### Calculator Program (`calculator.py`)
![Calculator Program Output](screenshots/calculator_output.png)

### Student Marks Program (`student_marks.py`)
![Student Marks Program Output](screenshots/student_marks_output.png)
