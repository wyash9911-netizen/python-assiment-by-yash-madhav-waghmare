#Name - yash madhav waghmare
#Rollno. - 2501060073
#Course - Programming for Problem Solving using Python
#Program - BCA (AI & DS)

import csv
import statistics  # For median calculation

def get_data():
    """Prompt user to choose data input method and return marks dictionary."""
    print("Welcome to the Gradebook Analyzer!")
    print("Choose an option:")
    print("1. Manual entry of student names and marks")
    print("2. Load from a CSV file (format: Name,Marks)")
    
    choice = input("Enter 1 or 2: ").strip()
    
    marks = {}
    
    if choice == "1":
        # Manual entry
        num_students = int(input("Enter the number of students: "))
        for i in range(num_students):
            name = input(f"Enter name of student {i+1}: ").strip()
            mark = float(input(f"Enter mark for {name}: "))
            marks[name] = mark
    elif choice == "2":
        # CSV import
        filename = input("Enter the CSV filename (e.g., students.csv): ").strip()
        try:
            with open(filename, 'r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    name = row['Name'].strip()
                    mark = float(row['Marks'])
                    marks[name] = mark
        except FileNotFoundError:
            print("File not found. Please try again.")
            return get_data()
        except KeyError:
            print("CSV must have 'Name' and 'Marks' columns.")
            return get_data()
    else:
        print("Invalid choice. Please try again.")
        return get_data()
    
    return marks

def calculate_average(marks_dict):
    """Calculate and return the average of marks."""
    if not marks_dict:
        return 0
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    """Calculate and return the median of marks."""
    if not marks_dict:
        return 0
    marks_list = sorted(marks_dict.values())
    return statistics.median(marks_list)

def find_max_score(marks_dict):
    """Find and return the maximum score."""
    if not marks_dict:
        return 0
    return max(marks_dict.values())

def find_min_score(marks_dict):
    """Find and return the minimum score."""
    if not marks_dict:
        return 0
    return min(marks_dict.values())

def assign_grades(marks_dict):
    """Assign letter grades and return grades dictionary and distribution count."""
    grades = {}
    distribution = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
    
    for name, mark in marks_dict.items():
        if mark >= 90:
            grade = 'A'
        elif mark >= 80:
            grade = 'B'
        elif mark >= 70:
            grade = 'C'
        elif mark >= 60:
            grade = 'D'
        else:
            grade = 'F'
        grades[name] = grade
        distribution[grade] += 1
    
    return grades, distribution

def get_pass_fail(marks_dict):
    """Use list comprehension to get passed and failed students."""
    passed_students = [name for name, mark in marks_dict.items() if mark >= 40]
    failed_students = [name for name, mark in marks_dict.items() if mark < 40]
    return passed_students, failed_students

def print_analysis(marks_dict, grades, distribution, passed_students, failed_students):
    """Print statistical analysis, grade distribution, pass/fail, and table."""
    print("\n--- Statistical Analysis ---")
    print(f"Average: {calculate_average(marks_dict):.2f}")
    print(f"Median: {calculate_median(marks_dict):.2f}")
    print(f"Max Score: {find_max_score(marks_dict):.2f}")
    print(f"Min Score: {find_min_score(marks_dict):.2f}")
    
    print("\n--- Grade Distribution ---")
    for grade, count in distribution.items():
        print(f"{grade}: {count}")
    
    print("\n--- Pass/Fail Summary ---")
    print(f"Passed ({len(passed_students)}): {', '.join(passed_students)}")
    print(f"Failed ({len(failed_students)}): {', '.join(failed_students)}")
    
    print("\n--- Results Table ---")
    print("Name\t\tMarks\tGrade")
    print("-" * 30)
    for name, mark in marks_dict.items():
        grade = grades[name]
        print(f"{name}\t\t{mark:.2f}\t{grade}")

def main():
    """Main loop for the program."""
    while True:
        marks = get_data()
        if not marks:
            continue
        
        grades, distribution = assign_grades(marks)
        passed_students, failed_students = get_pass_fail(marks)
        print_analysis(marks, grades, distribution, passed_students, failed_students)
        
        print("\nOptions:")
        print("1. Run analysis again")
        print("2. Exit")
        choice = input("Enter 1 or 2: ").strip()
        if choice == "2":
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
