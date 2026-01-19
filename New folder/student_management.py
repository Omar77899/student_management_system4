class Course:
    def __init__(self, course_name):
        self.course_name = course_name

    def __str__(self):
        return self.course_name

class Student:
    def __init__(self, name, roll, password):
        self.name = name
        self.roll = roll
        self.courses = []
        self.__password = password

    # Enroll course
    def enroll_course(self, course):
        # File check
        try:
            with open("students.txt", "r") as file:
                for line in file:
                    if f"Roll: {self.roll}" in line and f"Course: {course.course_name}" in line:
                        print(f"Roll: {self.roll} already enrolled in {course.course_name}")
                        return
        except FileNotFoundError:
            pass

        # Runtime check
        for c in self.courses:
            if c.course_name == course.course_name:
                print(f"Roll: {self.roll} Already enrolled in {course.course_name}")
                return

        # Enroll
        self.courses.append(course)
        self.save_to_file(course)
        print(f"Roll: {self.roll} Enrolled {course.course_name} successfully")

    # Save data to file
    def save_to_file(self, course):
        with open("students.txt", "a") as file:
            file.write(f"Name: {self.name}, Roll: {self.roll}, Course: {course}\n")

    # Getter
    def get_password(self):
        return self.__password

    def __str__(self):
        course_names = ", ".join(str(course) for course in self.courses)
        return f"Name: {self.name}, Roll: {self.roll}, Courses: {course_names}"


# Show all students from file
def show_all_students():
    print("\nAll students from file")
    with open("students.txt", "r") as file:
        for line in file:
            print(line.strip())

    def update_user(self, user_id, name = None, email = None):
        if user_id not in self.users:
            print("user not found")
            return
        if name:
            self.users[user_id].name = name
        if email:
            self.users[user_id].email = email
        print(f'User "{user_id}" updated')

# Create courses
c1 = Course("Python")
c2 = Course("Math")

# Create student
s1 = Student("Omar", 101, "secret123")
print()
s2 = Student("Hossain", 102, "secret124")

# Enroll courses
s1.enroll_course(c1)
s1.enroll_course(c2)
print()
s2.enroll_course(c1)

# Print student info
print()
print(s1)
print(s2)

# Show saved data
print()
show_all_students()
