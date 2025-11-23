#!/usr/bin/env python3
class Assignment:
    def __init__(self, name, category, grade, weight):
        self.name = name
        self.category = category
        self.grade = grade
        self.weight = weight

    def weighted_score(self):
        return (self.grade / 100) * self.weight
    
class Gradebook:
    def __init__(self):
        self.assignments = []

    def add_assignment(self, assignment):
        self.assignments.append(assignment)

    def calculate_totals(self):
        fa_weighted  = 0
        sa_weighted = 0
        fa_weights = 0
        sa_weights = 0

        for assignment in self.assignments:
            if assignment.category == "FA":
                fa_weighted += assignment.weighted_score()
                fa_weights += assignment.weight

            else:
                sa_weighted += assignment.weighted_score()
                sa_weights += assignment.weight

        total_grade = fa_weighted + sa_weighted
        gpa = (total_grade / 100) * 5

        #Showing how Passed and who Failed
        fa_pass = fa_weighted >= 0.5 * fa_weights
        sa_pass = sa_weighted >= 0.5 * sa_weights
        status = "PASS" if (fa_pass and sa_pass) else "FAIL"

        return {
            "fa_weighted": fa_weighted,
            "sa_weighted": sa_weighted,
            "fa_weights": fa_weights,
            "sa_weights": sa_weights,
            "total_grade": total_grade,
            "gpa": gpa,
            "status": status 
        }
    
    def save_csv(self, filename):
        import csv
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Assignment", "Category", "Grade", "weight"])
            for assignment in self.assignments:
                writer.writerow([assignment.name, assignment.category,assignment.grade, assignment.weight])

def input_grade(prompt):
    while True:
        try:
           g = float(input(prompt))
           if 0 <= g <= 100:
            return g
        except:
            pass
        print("Grade must be between 0 and 100")

def input_weight(prompt):
    while True:
        try:
            w = float(input(prompt))
            if w > 0:
                return w
        except:
            pass
        print("weight must be a positive number.")

def input_category(prompt):
    while True:
        c = input(prompt).upper()
        if c in ("FA", "SA"):
            return c
        print("Category must be FA or SA.")

def main():
    book = Gradebook()

    while True:
        name = input("Assignment Name: ").strip()
        category = input_category("Category (FA/SA): ")
        grade = input_grade("Grade (0-100): ")
        weight = input_weight("Weight: ")

        a = Assignment(name, category, grade, weight)
        book.add_assignment(a)

        if input("Add another? (y/n): ").lower() != "y":
            break



    totals = book.calculate_totals()
    print("\n===== Final Summary ======")
    print("Formative Score:", totals["fa_weighted"])
    print("Summative Score:", totals["sa_weighted"])
    print("Total Grade:", totals["total_grade"])
    print("GPA:", totals["gpa"])
    print("Status:", totals["status"])

    book.save_csv("grades.csv")
    print("\nSaved to grades.csv")

if __name__ == "__main__":
    main()
