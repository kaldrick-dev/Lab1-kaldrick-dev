"""
Grade Generator Calculator
Interactively collects assignment details, calculates final grade, and exports to CSV.
"""

import csv

class Assignment:
    """Represents a single assignment with its properties."""

    def __init__(self, name:str, category:str, grade:float, weight:float):
        self.name = name
        self.category = category.upper()
        self.grade = grade
        self.weight = weight

    def weighted_grade(self):
        """Calculate the weighted grade for this assignment."""
        return (self.grade / 100) * self.weight

    def to_dict(self):
        """Convert assignment to dictionary for CSV export."""
        return {
            'Assignment': self.name,
            'Category': self.category,
            'Grade': self.grade,
            'Weight': self.weight
        }


class GradeCalculator:
    """Handles grade calculations and validation."""

    def __init__(self):
        self.assignments = []

    def add_assignment(self, assignment):
        """Add an assignment to the calculator."""
        self.assignments.append(assignment)

    def calculate_category_totals(self):
        """
        Calculate totals for each category.
        Returns: (fa_total, fa_weight, sa_total, sa_weight)
        """
        fa_total = sum(a.weighted_grade() for a in self.assignments if a.category == 'FA')
        fa_weight = sum(a.weight for a in self.assignments if a.category == 'FA')
        sa_total = sum(a.weighted_grade() for a in self.assignments if a.category == 'SA')
        sa_weight = sum(a.weight for a in self.assignments if a.category == 'SA')

        return fa_total, fa_weight, sa_total, sa_weight

    def calculate_final_grade(self):
        """Calculate the total final grade."""
        fa_total, _, sa_total, _ = self.calculate_category_totals()
        return fa_total + sa_total

    def calculate_gpa(self):
        """Calculate GPA on a 5.0 scale."""
        total_grade = self.calculate_final_grade()
        return (total_grade / 100) * 5.0

    def check_pass_fail(self):
        """
        Determine if student passes based on 50% requirement in both categories.
        Returns: (pass_status, message)
        """
        fa_total, fa_weight, sa_total, sa_weight = self.calculate_category_totals()

        # Check if both categories have assignments
        if fa_weight == 0 or sa_weight == 0:
            return False, "Both Formative and Summative assignments required"

        fa_percentage = (fa_total / fa_weight) * 100
        sa_percentage = (sa_total / sa_weight) * 100

        fa_passed = fa_percentage >= 50
        sa_passed = sa_percentage >= 50

        if fa_passed and sa_passed:
            return True, "PASS"
        elif not fa_passed and not sa_passed:
            return False, f"FAIL (FA: {fa_percentage:.1f}%, SA: {sa_percentage:.1f}%)"
        elif not fa_passed:
            return False, f"FAIL (FA: {fa_percentage:.1f}% - below 50%)"
        else:
            return False, f"FAIL (SA: {sa_percentage:.1f}% - below 50%)"

    def export_to_csv(self, filename = 'grades.csv'):
        """Export all assignments to a CSV file."""
        with open(filename, 'w', newline='') as csvfile:
            fieldnames = ['Assignment', 'Category', 'Grade', 'Weight']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()
            for assignment in self.assignments:
                writer.writerow(assignment.to_dict())

        print(f"\nData exported to {filename}")


def validate_grade(grade_str):
    """Validate and return grade as float (0-100)."""
    try:
        grade = float(grade_str)
        if 0 <= grade <= 100:
            return grade
        else:
            raise ValueError("Grade must be between 0 and 100")
    except ValueError as e:
        raise ValueError(f"Invalid grade: {e}")


def validate_category(category_str:str)->str:
    """Validate and return category as uppercase."""
    category = category_str.strip().upper()
    if category in ['FA', 'SA']:
        return category
    else:
        raise ValueError("Category must be 'FA' (Formative) or 'SA' (Summative)")


def validate_weight(weight_str:str)->float:
    """Validate and return weight as positive float."""
    try:
        weight = float(weight_str)
        if weight > 0:
            return weight
        else:
            raise ValueError("Weight must be a positive number")
    except ValueError as e:
        raise ValueError(f"Invalid weight: {e}")


def get_assignment_input():
    """Prompt user for assignment details with validation."""
    print("\n--- Enter Assignment Details ---")

    # Get assignment name
    name = input("Assignment Name: ").strip()
    while not name:
        print("Assignment name cannot be empty.")
        name = input("Assignment Name: ").strip()

    # Get and validate category
    while True:
        try:
            category_input = input("Category (FA for Formative, SA for Summative): ").strip()
            category = validate_category(category_input)
            break
        except ValueError as e:
            print(f"Error: {e}")

    # Get and validate grade
    while True:
        try:
            grade_input = input("Grade Obtained (0-100): ").strip()
            grade = validate_grade(grade_input)
            break
        except ValueError as e:
            print(f"Error: {e}")

    # Get and validate weight
    while True:
        try:
            weight_input = input("Weight: ").strip()
            weight = validate_weight(weight_input)
            break
        except ValueError as e:
            print(f"Error: {e}")

    return Assignment(name, category, grade, weight)


def print_summary(calculator: GradeCalculator):
    """Print a formatted summary of all grades and calculations."""
    
    print("\n---RESULTS---")

    # Calculate and display totals
    fa_total, fa_weight, sa_total, sa_weight = calculator.calculate_category_totals()
    total_grade = calculator.calculate_final_grade()
    gpa = calculator.calculate_gpa()
    passed, _ = calculator.check_pass_fail()

    print(f"Total Formative:     {fa_total:.2f} / {fa_weight:.2f} "
          f"({(fa_total/fa_weight*100) if fa_weight > 0 else 0:.1f}%)")
    print(f"Total Summative:     {sa_total:.2f} / {sa_weight:.2f} "
          f"({(sa_total/sa_weight*100) if sa_weight > 0 else 0:.1f}%)")
    print(f"\nTotal Grade:              {total_grade:.2f} / 100.00")
    print(f"GPA:          {gpa:.2f}")
    print(f"\nStatus:                   {'PASS' if passed else 'FAIL'}")
    print("="*60 + "\n")


def main():
    """Main function to run the grade generator."""
    print("="*60)
    print("GRADE GENERATOR CALCULATOR")
    print("="*60)
    print("\nThis program calculates your final grade based on assignment")
    print("details you provide. You can enter multiple assignments.")

    calculator = GradeCalculator()

    # Collect assignments
    while True:
        try:
            assignment = get_assignment_input()
            calculator.add_assignment(assignment)
            print(f"Assignment '{assignment.name}' added successfully!")

            # Ask if user wants to add another
            while True:
                continue_input = input("\nAdd another assignment? (y/n): ").strip().lower()
                if continue_input in ['y', 'n', 'yes', 'no']:
                    break
                print("Please enter 'y' for yes or 'n' for no.")

            if continue_input in ['n', 'no']:
                break

        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            return
        except Exception as e:
            print(f"\nUnexpected error: {e}")
            print("Please try again.")

    # Check if any assignments were entered
    if not calculator.assignments:
        print("\nNo assignments entered. Exiting.")
        return

    # Print summary
    print_summary(calculator)

    # Export to CSV
    try:
        calculator.export_to_csv()
    except Exception as e:
        print(f"\nError exporting to CSV: {e}")


if __name__ == "__main__":
    main()
