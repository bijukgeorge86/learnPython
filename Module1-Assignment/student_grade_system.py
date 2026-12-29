"""
Student Grade Management System
Module End Assignment 1 - Python Programming

Description:
    Collects 5 subject marks from the user, validates numeric type and range (0-100),
    stores them in a list, calculates the average, and assigns a letter grade using
    modular user-defined functions.
"""


def calculate_average(marks):
    """
    Calculates the arithmetic mean of a list of numeric marks.

    Parameters:
        marks (list[float]): A list containing 5 validated numeric marks (0 to 100).

    Returns:
        float: The calculated average mark.
    """
    # Guard against an empty list to avoid ZeroDivisionError
    if not marks:
        return 0.0

    # Compute total using built-in sum() and divide by list length
    total_marks = sum(marks)
    average = total_marks / len(marks)
    return average


def get_grade(average):
    """
    Classifies the average mark into a letter grade using if-elif-else logic.

    Grading Criteria:
        A: average >= 90
        B: 80 <= average < 90
        C: 70 <= average < 80
        D: 60 <= average < 70
        F: average < 60

    Parameters:
        average (float): The student's average mark.

    Returns:
        str: Letter grade ('A', 'B', 'C', 'D', or 'F').
    """
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def get_validated_marks(subject_count=5):
    """
    Prompts the user to enter space-separated marks for the specified number
    of subjects and validates count, numeric type, and valid range (0-100).

    Parameters:
        subject_count (int): Number of subjects required (default is 5).

    Returns:
        list[float]: A list of validated numeric marks.
    """
    while True:
        raw_input = input(f"Enter marks for {subject_count} subjects: ").strip()
        tokens = raw_input.split()

        # Validation 1: Ensure exactly 5 values are provided
        if len(tokens) != subject_count:
            print(
                f"Invalid input: Expected {subject_count} marks, "
                f"but received {len(tokens)}. Please try again.\n"
            )
            continue

        marks = []
        is_valid = True

        for token in tokens:
            try:
                # Validation 2: Convert string to float (raises ValueError if non-numeric)
                mark = float(token)
            except ValueError:
                print(
                    f"Invalid input: '{token}' is not a valid number. "
                    "Please enter numeric values only.\n"
                )
                is_valid = False
                break

            # Validation 3: Ensure mark falls within the inclusive range [0, 100]
            if 0 <= mark <= 100:
                marks.append(mark)
            else:
                print(
                    f"Invalid input: Mark '{mark}' is out of range. "
                    "Each mark must be between 0 and 100.\n"
                )
                is_valid = False
                break

        if is_valid:
            return marks


def display_results(average, grade):
    """
    Displays the calculated average and final grade in a clean, readable format.

    Parameters:
        average (float): The student's average mark.
        grade (str): The student's final letter grade.
    """
    print(f"Average Marks: {average:.1f}")
    print(f"Grade: {grade}")


def main():
    """
    Main entry point coordinating input collection, calculation,
    grade classification, and formatted output.
    """
    # Step 1: Collect and validate marks for 5 subjects
    subject_marks = get_validated_marks(subject_count=5)

    # Step 2: Calculate the average using the user-defined function
    average_marks = calculate_average(subject_marks)

    # Step 3: Determine the letter grade based on the average
    final_grade = get_grade(average_marks)

    # Step 4: Display formatted output
    display_results(average_marks, final_grade)


if __name__ == "__main__":
    main()