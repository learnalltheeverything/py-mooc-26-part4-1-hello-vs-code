# Part 05-26_student_database
# Write your solution here
def add_student(students: dict, name: string) -> None:
    students[name] = []

def print_student(students: dict, name: str) -> None:
    if not name in students:
        print(f"{name}: no such person in the database")
        return

    print(name + ":")
    if len(students[name]) < 1:
        print(" no completed courses")
        return

    print(f" {len(students[name])} completed courses:")
    for course in students[name]:
        course_title = course[0]
        course_grade = course[1]
        print(f"  {course_title} {course_grade}")

    average = sum([course[1] for course in students[name]]) / len(students[name])
    print(" average grade", average)

def add_course(students: dict, name: str, course: tuple[str, int]) -> None:
    course_name = course[0]
    grade = course[1]

    # Abort if grade is 0
    if grade < 1:
        return

    # Abort if higher grade already registered
    for c in students[name]:
        if c[0] == course_name and c[1] >= grade:
            return

    # Modify if grade higher than existing course
    for c in students[name]:
        if c[0] == course_name and c[1] < grade:
            students[name].remove(c)
            students[name].append(course)
            return

    # Course is not yet taken, append
    students[name].append(course)


def summary(students: dict) -> None:
    print("students", len(students))
    
    completions = {}   # completions = {number: "name"}
    averages = {}      # averages = {number: "name"}
    for name in students:
        course_count = len(students[name])
        completions[course_count] = name

        average = sum([course[1] for course in students[name]]) / len(students[name])
        averages[average] = name

    max_completed = max(completions.keys())
    best_average = max(averages.keys())

    print("most courses completed", max_completed, completions[max_completed])

    print("best average grade", best_average, averages[best_average])


if __name__ == "__main__":
    students = {}

    # Part 1:
    add_student(students, "Peter")
    add_student(students, "Eliza")
    print_student(students, "Peter")
    print_student(students, "Eliza")
    print_student(students, "Jack")

    # Part 2:
    add_course(students, "Peter", ("Introduction to Programming", 3))
    add_course(students, "Peter", ("Advanced Course in Programming", 2))
    print_student(students, "Peter")

    # Part 3:
    add_course(students, "Peter", ("Data Structures and Algorithms", 0))
    add_course(students, "Peter", ("Introduction to Programming", 2))
    print_student(students, "Peter")

    # Part 4:
    add_course(students, "Peter", ("Data Structures and Algorithms", 1))
    add_course(students, "Eliza", ("Introduction to Programming", 5))
    add_course(students, "Eliza", ("Introduction to Computer Science", 4))
    summary(students)
