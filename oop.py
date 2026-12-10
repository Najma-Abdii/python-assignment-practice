#part9
class Library:
    def __init__(self):
        # list of titles
        self.books = []
        # title -> borrower
        self.borrowed = {}

    def add_book(self, title):
        self.books.append(title)

    def borrow_book(self, title, person):
        self.borrowed[title] = person


my_library = Library()

#match every task with a "single method call"
my_library.add_book("The river and the source")
my_library.borrow_book("The river and the source", "Zuhuur")

book_title = "The river and the source"
book_person = my_library.borrowed["The river and the source"]
print(book_title, book_person)

#part10 The Inventory class;
#the new twist now is(a dictionary inside a dictionary).
class Inventory:
    def __init__(self):
        self.items = {}

    #2nd step:item_id, item_name, stock_count, and price
    def add_item(self, item_id, item_name, stock_count, price):
        self.items[item_id] = {"item_name": item_name, "stock_count": stock_count, "price": price}

    #(add_item)takes all four details and stores them under the id.
    def update_item(self, item_id, stock_count):
        self.items[item_id]["stock_count"] = stock_count

    def check_item_details(self, item_id):
        print(self.items[item_id])

#Key takeaways: The 4 details(create,add, update, check);
#Every method uses the same dictionary (self.items),
#which is why self is always the first parameter.
#A colon : means "an indented block comes next."

#part 11.
class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self._grades = {}

    def add_grade(self, course_code, score):
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0 and 100")
        self._grades[course_code] = score

    def get_grade(self, course_code):
        return self._grades.get(course_code)

    def get_average(self):
        if not self._grades:
            return 0.0
        return sum(self._grades.values()) / len(self._grades)

    def __repr__(self):
        return f"ID: {self.student_id} | {self.name} | GPA Avg: {self.get_average()}%"
s = Student("S101", "Najma Abdirahman")
s.add_grade("CS101", 84.5)
#s.add_grade("CS101", 254).....this would now raise a "ValueError"
print(s)

#course class
class Course:
    def __init__(self, course_code, title):
        self.course_code = course_code
        self.title = title
        self.enrolled_students = []

    def enroll_student(self, student):
        # if student is already in the list: stop (return)
        # otherwise: append the whole Student object
        if student not in self.enrolled_students:
            self.enrolled_students.append(student)

    def get_class_average(self):
        scores = []
        for student in self.enrolled_students:
            grade = student.get_grade(self.course_code)
            if grade is not None:
                scores.append(grade)
        if not scores:
            return 0.0
        return sum(scores) / len(scores)

c = Course("CS101", "Intro to Programming")
c.enroll_student(s)
c.enroll_student(s)                  # duplicate, should be ignored
print(len(c.enrolled_students))      # expected: 1
print(c.get_class_average())         # expected: 84.5

#student manager 
#course_code -> Course object and the
#student_id -> Student object.
class StudentManager:
    def __init__(self):
        self.students = {}  
        self.courses = {}   

    def add_student(self, student_id, name):
        if student_id in self.students:
            raise ValueError("Student already exists")
        self.students[student_id] = Student(student_id, name)

    def create_course(self, course_code, title):
        if course_code in self.courses:
            raise ValueError("Course already exists")
        self.courses[course_code] = Course(course_code, title)

    def enroll_student(self, student_id, course_code):
        if student_id not in self.students:
            raise ValueError("Student not found")
        if course_code not in self.courses:
            raise ValueError("Course not found")
        student = self.students[student_id]
        course = self.courses[course_code]
        course.enroll_student(student)

    def record_grade(self, student_id, course_code, score):
        if student_id not in self.students:
            raise ValueError("Student not found")
        student = self.students[student_id]
        student.add_grade(course_code, score)

    def top_student(self):
        if not self.students:
            return None
        return max(self.students.values(), key=lambda s: s.get_average())
m = StudentManager()
m.add_student("S101", "mammito eunice")
m.create_course("CS101", "Intro to Programming")
m.enroll_student("S101", "CS101")
m.record_grade("S101", "CS101", 90)
print(m.top_student())

#last task is... The menu loop
def main():
    manager = StudentManager()

    while True:
        print("\n--- Moringa School Student Management System ---")
        print("1. Add student")
        print("2. Create course")
        print("3. Enroll student")
        print("4. Record grade")
        print("5. Show top student")
        print("0. Exit")

        choice = input("Choose: ")

        if choice == "1":
            student_id = input("Student ID: ")
            name = input("Name: ")
            try:
                manager.add_student(student_id, name)
                print("Student added")
            except ValueError as error:
                print(error)
        elif choice == "2":
            course_code = input("Course code: ")
            title = input("Title: ")
            try:
                manager.create_course(course_code, title)
                print("Course created")
            except ValueError as error:
                print(error)
        elif choice == "3":
            student_id = input("Student ID: ")
            course_code = input("Course code: ")
            try:
                manager.enroll_student(student_id, course_code)
                print("Student enrolled")
            except ValueError as error:
                print(error)
        elif choice == "4":
            student_id = input("Student ID: ")
            course_code = input("Course code: ")
            try:
                score = float(input("Score: "))
                manager.record_grade(student_id, course_code, score)
                print("Grade recorded")
            except (ValueError, TypeError) as error:
                print(error)
        elif choice == "5":
            print(manager.top_student())
        elif choice == "0":
            print("Thanks for now,go play go play!")
            break
        else:
            print("Invalid choice")

main()