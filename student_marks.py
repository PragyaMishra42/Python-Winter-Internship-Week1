"""
Student Marks and Grade Calculator - Week 1 Python Internship Assignment.

Assumed Grade Boundaries (out of 100 marks per subject, 500 total marks):
- 90% and above       : Grade A
- 75% to 89.99%       : Grade B
- 60% to 74.99%       : Grade C
- 40% to 59.99%       : Grade D
- Below 40%           : Fail
"""

TOTAL_SUBJECTS = 5
MAX_MARKS_PER_SUBJECT = 100
MAX_TOTAL_MARKS = TOTAL_SUBJECTS * MAX_MARKS_PER_SUBJECT


def assign_grade(percentage: float) -> str:
    """Assign a grade (A, B, C, D, or Fail) based on documented boundaries."""
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "Fail"


def format_marks(value: float) -> str:
    """Format whole-number marks cleanly without trailing .0."""
    return str(int(value)) if value.is_integer() else str(round(value, 2))


def main() -> None:
    """Collect marks for 5 subjects, compute total and percentage, and assign grade."""
    print("=== Student Marks & Grade Calculator ===")
    print(f"Enter marks out of {MAX_MARKS_PER_SUBJECT} for {TOTAL_SUBJECTS} subjects.\n")

    marks: list[float] = []
    for i in range(1, TOTAL_SUBJECTS + 1):
        try:
            score = float(input(f"Enter marks for Subject {i}: "))
        except ValueError:
            print("Error: Invalid input. Please enter numeric marks.")
            return

        if not (0 <= score <= MAX_MARKS_PER_SUBJECT):
            print(
                f"Error: Marks for Subject {i} must be between 0 and {MAX_MARKS_PER_SUBJECT}."
            )
            return
        marks.append(score)

    total_marks = sum(marks)
    percentage = (total_marks / MAX_TOTAL_MARKS) * 100
    grade = assign_grade(percentage)

    print("\n--- Result Summary ---")
    for idx, score in enumerate(marks, start=1):
        print(f"Subject {idx}: {format_marks(score)} / {MAX_MARKS_PER_SUBJECT}")

    print(f"Total Marks : {format_marks(total_marks)} / {MAX_TOTAL_MARKS}")
    print(f"Percentage  : {percentage:.2f}%")
    print(f"Grade       : {grade}")


if __name__ == "__main__":
    main()
