"""
Student Lists & Class Analysis - Week 2 Python Internship Assignment.
Stores names and marks of 10 students in lists and prints the topper,
lowest scorer, class average, and number of students scoring above average.
"""


def analyze_class(student_names: list[str], student_marks: list[int | float]) -> None:
    """Compute and display class performance statistics from parallel student lists."""
    if len(student_names) != len(student_marks) or not student_names:
        print("Error: Student names and marks lists must be non-empty and equal in length.")
        return

    total_students = len(student_names)
    highest_mark = max(student_marks)
    lowest_mark = min(student_marks)
    class_average = sum(student_marks) / total_students

    toppers = [n for n, m in zip(student_names, student_marks) if m == highest_mark]
    lowest_scorers = [n for n, m in zip(student_names, student_marks) if m == lowest_mark]
    above_avg = [(n, m) for n, m in zip(student_names, student_marks) if m > class_average]

    print("=== Student Class Performance Report ===")
    print(f"{'No.':<4} {'Student Name':<18} {'Marks':>6}")
    print("-" * 30)
    for idx, (name, mark) in enumerate(zip(student_names, student_marks), start=1):
        print(f"{idx:<4} {name:<18} {mark:>6}")

    print("\n--- Class Summary ---")
    print(f"Topper               : {', '.join(toppers)} ({highest_mark} marks)")
    print(f"Lowest Scorer        : {', '.join(lowest_scorers)} ({lowest_mark} marks)")
    print(f"Class Average        : {class_average:.2f} marks")
    print(f"Students Above Avg   : {len(above_avg)} out of {total_students}")
    print("Above-Average List   : " + ", ".join(f"{n} ({m})" for n, m in above_avg))


def main() -> None:
    """Define 10 students' names and marks in lists and display the class analysis."""
    student_names = [
        "Aarav Sharma", "Pragya Kumari", "Rohan Verma", "Ananya Gupta", "Kabir Singh",
        "Meera Patel", "Vikram Nair", "Sneha Iyer", "Aditya Joshi", "Nisha Das",
    ]
    student_marks = [88, 95, 72, 91, 64, 79, 53, 84, 69, 77]

    analyze_class(student_names, student_marks)


if __name__ == "__main__":
    main()
