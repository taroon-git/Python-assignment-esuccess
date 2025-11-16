

# Q2. File Handling
# Write a Python program to read a text file students.txt (each line contains a student's name and
# marks separated by a comma) and print:•Top 3 students with highest marks
# •Average marks of the class


def process_student_marks(filename):
    students = []

    ## read the file

    with open(filename, "r") as file:
        for line in file:
            name, marks = line.strip().split(",")
            students.append((name.strip(), int(marks.strip())))

        ## sorting by marks

        student_sorted = sorted(students, key=lambda x: x[1], reverse=True)

        top_3 = student_sorted[:3]

        ## Now average
        avg_marks = sum(m for _, m in students) / len(students)


        ## print the output

        print("Top 3 students :")
        for name, marks in top_3:
            print(f"{name} ({marks})")

        print(f"\nAverage marks: {avg_marks: .1f}")


process_student_marks("students.txt")



