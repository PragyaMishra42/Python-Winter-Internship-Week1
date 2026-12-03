# Python Winter Internship — Pragya Kumari

This repository contains the completed weekly assignments, Google Colab notebooks, tested Python scripts, output screenshots, and reports for the **Python Winter Internship**.

---

## Repository Structure

```text
Python-Winter-Internship-Week1/
├── README.md
├── .gitignore
├── Python_Internship_Week1.ipynb
├── calculator.py
├── student_marks.py
├── Week1_Internship_Report.docx
├── Week1_Internship_Report_Final.docx
├── Python_Internship_Week2.ipynb
├── multiplication_table.py
├── student_class_analysis.py
├── guess_the_number.py
├── Week2_Internship_Report_Final.docx
├── Python_Internship_Week3.ipynb
├── phone_book.py
├── sentence_analyzer.py
├── Week3_Internship_Report.docx
├── Python_Internship_Week4.ipynb
├── expense_tracker.py
├── expenses.csv
├── Week4_Internship_Report.docx
└── screenshots/
    ├── calculator_output.png
    ├── student_marks_output.png
    ├── multiplication_table_output.png
    ├── student_class_analysis_output.png
    ├── guess_the_number_output.png
    ├── phone_book_output.png
    ├── sentence_analyzer_output.png
    ├── expense_tracker_operations.png
    └── expense_tracker_summaries.png
```

---

## Week 1: Python Basics, Calculator & Student Marks

**Live Google Colab Notebook (Week 1):** [Open Week 1 in Google Colab](https://colab.research.google.com/drive/1WdEJYbAQcr9mQuKvVOP-fkXpzaZ-bdC6?usp=sharing)

### Objectives Completed
1. **Python Basics:** Summary (~100 words) of variables, data types (`int`, `float`, `str`, `bool`), and `if-else` statements with the [Official Python Tutorial Reference](https://docs.python.org/3/tutorial/introduction.html) in `Python_Internship_Week1.ipynb`.
2. **Calculator Program (`calculator.py`):** Prompts for two numbers and an operator (`+`, `-`, `*`, `/`), prints the result, and handles division by zero.
3. **Student Marks & Grade Program (`student_marks.py`):** Accepts marks in 5 subjects (100 marks max each, 500 total), computes total and percentage, and assigns grades (`90%+` A, `75%–89.99%` B, `60%–74.99%` C, `40%–59.99%` D, `<40%` Fail).
4. **Final Report:** `Week1_Internship_Report_Final.docx` (and original `Week1_Internship_Report.docx`).

### How to Run Week 1 Programs Locally
```bash
python calculator.py
python student_marks.py
```

### Week 1 Output Screenshots
- **Calculator (`calculator.py`):**
  ![Calculator Program Output](screenshots/calculator_output.png)
- **Student Marks (`student_marks.py`):**
  ![Student Marks Program Output](screenshots/student_marks_output.png)

---

## Week 2: Loops and Lists

**Live Google Colab Notebook (Week 2):** [Open Week 2 in Google Colab](https://colab.research.google.com/drive/1eOjd6PzRitFlFSXNjmflFFGS6azNmKKw?usp=sharing)  
**Week 2 Final Report:** `Week2_Internship_Report_Final.docx`

### Objectives Completed
1. **Multiplication Table (`multiplication_table.py`):** Prompts the user for a number and prints its multiplication table (`1` to `10`) using a `for` loop.
2. **Student Lists & Class Analysis (`student_class_analysis.py`):** Stores names and marks of **10 students** in lists and prints the **topper**, **lowest scorer**, **class average**, and **number of students scoring above average**.
3. **Guess the Number Game (`guess_the_number.py`):** Uses a `while` loop and the `random` module (`1`–`100`) to display **Too High** or **Too Low**, count attempts, and report the number of tries when guessed correctly.

### How to Run Week 2 Programs Locally
```bash
python multiplication_table.py
python student_class_analysis.py
python guess_the_number.py
```

### Google Colab Instructions (Week 2)
- **Direct Google Colab Link:** https://colab.research.google.com/drive/1eOjd6PzRitFlFSXNjmflFFGS6azNmKKw?usp=sharing

1. Open the direct Google Colab link above (or upload `Python_Internship_Week2.ipynb` via **File → Upload notebook** in [Google Colab](https://colab.research.google.com/)).
2. Click **Connect** to start a Python 3 runtime and execute each cell top-to-bottom (`Shift + Enter`).

### Week 2 Output Screenshots
- **Multiplication Table (`multiplication_table.py`):**
  ![Multiplication Table Output](screenshots/multiplication_table_output.png)
- **Student Class Analysis (`student_class_analysis.py`):**
  ![Student Class Analysis Output](screenshots/student_class_analysis_output.png)
- **Guess the Number (`guess_the_number.py`):**
  ![Guess the Number Output](screenshots/guess_the_number_output.png)

---

## Week 3: Functions and Dictionaries

**Live Google Colab Notebook (Week 3):** [Open Week 3 in Google Colab](https://colab.research.google.com/drive/1gfrYrHT3UAhLzFePTBqgl6UiV98DCCyI?usp=sharing)  
**Week 3 Report:** `Week3_Internship_Report.docx`

### Objectives Completed
1. **Functions & Dictionaries Explanation:** Concise (~100-word) explanation with Python examples and official Python 3 Tutorial links ([Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions), [Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)).
2. **Menu-Driven Phone Book (`phone_book.py`):** Dictionary-based contact manager (`name -> phone number`) implemented with separate reusable functions (`add_contact`, `search_contact`, `update_contact`, `delete_contact`) inside a repeating loop.
3. **Sentence Analysis Function (`sentence_analyzer.py`):** Reusable `analyze_sentence()` function using a dictionary to compute total word count, longest word, and case-insensitive word frequencies.
4. **Week 3 Report (`Week3_Internship_Report.docx`):** 3-page formatted Word report with worked examples, testing & debugging table, source code, genuine terminal screenshots, live Colab link, and conclusion.

### Files Created
- `phone_book.py`
- `sentence_analyzer.py`
- `Python_Internship_Week3.ipynb`
- `Week3_Internship_Report.docx`
- `screenshots/phone_book_output.png`
- `screenshots/sentence_analyzer_output.png`

### Features Implemented
- **Phone Book (`phone_book.py`):** Add, search, update, delete, and exit operations; prevents empty contact names/numbers; blocks duplicate additions; handles missing contacts and invalid menu choices gracefully.
- **Sentence Analyzer (`sentence_analyzer.py`):** Case-insensitive word frequency dictionary, punctuation stripping, empty/whitespace sentence handling, and multi-sentence test runner.

### How to Run Week 3 Programs Locally
```bash
python phone_book.py
python sentence_analyzer.py
```

### Google Colab Instructions (Week 3)
- **Direct Google Colab Link:** https://colab.research.google.com/drive/1gfrYrHT3UAhLzFePTBqgl6UiV98DCCyI?usp=sharing

1. Open the direct Google Colab link above (or open `Python_Internship_Week3.ipynb` in [Google Colab](https://colab.research.google.com/)).
2. Click **Connect** to start a Python 3 runtime and execute all cells top-to-bottom (`Shift + Enter`).

### Week 3 Output Screenshots
- **Phone Book (`phone_book.py`):**
  ![Phone Book Program Output](screenshots/phone_book_output.png)
- **Sentence Analyzer (`sentence_analyzer.py`):**
  ![Sentence Analyzer Output](screenshots/sentence_analyzer_output.png)

---

## Week 4: Mini Project – Expense Tracker

**Live Google Colab Notebook (Week 4):** [Open Week 4 in Google Colab](https://colab.research.google.com/drive/1qUWlTupEh-zzH7foGIrs2yvhREb_4T17?usp=sharing)  
**Week 4 Report:** `Week4_Internship_Report.docx`  
**Sample Dataset:** `expenses.csv` (15 November 2026 sample expenses)

### Objectives Completed
1. **Menu-Driven Expense Tracker (`expense_tracker.py`):** Supports adding validated expenses (Date `YYYY-MM-DD`, non-empty Category, positive Amount), viewing all expenses, computing category-wise totals, computing monthly summaries, and exiting cleanly.
2. **CSV Persistence (`csv` module):** Auto-loads `expenses.csv` on startup, handles missing CSV files gracefully, and saves updated records on every addition without losing previous entries.
3. **15 Sample Expenses & Monthly Summary (November 2026):**
   - **Total Spent:** `Rs. 9,726.00` (across 15 records and 6 categories)
   - **Highest Category:** `Bills` (`Rs. 2,249.00`)
   - **Average Spending / Calendar Day:** `Rs. 324.20` (`9726.00 / 30` calendar days in November 2026)
4. **Notebook & Report:** `Python_Internship_Week4.ipynb` (top-to-bottom runnable in Colab) and `Week4_Internship_Report.docx` (4-page report with source code, sample data, verified calculations, testing summary, screenshots, 5-line reflection, and 3 future features).

### Files Created
- `expense_tracker.py`
- `expenses.csv`
- `Python_Internship_Week4.ipynb`
- `Week4_Internship_Report.docx`
- `screenshots/expense_tracker_operations.png`
- `screenshots/expense_tracker_summaries.png`

### How to Run Week 4 Program Locally
```bash
python expense_tracker.py
```

### Google Colab Instructions (Week 4)
- **Direct Google Colab Link:** https://colab.research.google.com/drive/1qUWlTupEh-zzH7foGIrs2yvhREb_4T17?usp=sharing

1. Open the direct Google Colab link above (or open `Python_Internship_Week4.ipynb` in [Google Colab](https://colab.research.google.com/)).
2. Click **Connect** to start a Python 3 runtime and execute all cells top-to-bottom (`Shift + Enter`).

### Week 4 Output Screenshots
- **Add Expense, Validation, CSV Persistence & View All (`expense_tracker.py`):**
  ![Expense Tracker Operations](screenshots/expense_tracker_operations.png)
- **Category-Wise & Monthly Summary (`expense_tracker.py`):**
  ![Expense Tracker Summaries](screenshots/expense_tracker_summaries.png)

---

## Technologies Used
- **Language:** Python 3 (tested locally on Python 3.11.9)
- **Notebooks:** Google Colab / Jupyter Notebook (`.ipynb`, `nbformat` v4)
- **Libraries for Reports & Visuals:** `python-docx`, `Pillow`
- **Version Control:** Git & GitHub
