"""
Year 11 Python Assignment: Student Grade Calculator

Instructions:
Complete the three functions below according to their docstrings.
Do not change the function names or parameter lists.
"""

def calculate_percentage(score: float, total: float) -> float:
    """
    Calculates the percentage given a earned score and total possible score.
    Returns the percentage rounded to 1 decimal place.
    Example: calculate_percentage(40, 50) -> 80.0
    """
    # TODO: Implement this function
    pass


def assign_grade(percentage: float) -> str:
    """
    Returns a letter grade based on the percentage score:
    - 90 or higher: 'A'
    - 80 to 89.9:   'B'
    - 70 to 79.9:   'C'
    - 60 to 69.9:   'D'
    - Below 60:     'F'
    """
    # TODO: Implement this function
    pass


def is_passing(grade: str) -> bool:
    """
    Returns True if the grade is 'A', 'B', 'C', or 'D'.
    Returns False if the grade is 'F'.
    """
    # TODO: Implement this function
    pass


if __name__ == "__main__":
    # Optional manual test runner for students
    score = float(input("Enter earned score: "))
    total = float(input("Enter total score: "))
    pct = calculate_percentage(score, total)
    grade = assign_grade(pct)
    
    print(f"Percentage: {pct}%")
    print(f"Grade: {grade}")
    print(f"Passing status: {'Pass' if is_passing(grade) else 'Fail'}")
