from student import Student
from course import Course
from command import CourseService, EnrollCommand, DropCommand
from memento import Caretaker

# Create students
alice = Student("Alice")
bob = Student("Bob")
charlie = Student("Charlie")

# Create courses
python_course = Course("Python Programming")
java_course = Course("Java Programming")

# Create receiver and caretaker
service = CourseService()
caretaker = Caretaker()

# Create commands
enroll_alice_python = EnrollCommand(service, alice, python_course)
enroll_bob_python = EnrollCommand(service, bob, python_course)
enroll_charlie_java = EnrollCommand(service, charlie, java_course)
drop_alice_python = DropCommand(service, alice, python_course)

# Execute commands with Memento save
caretaker.save(python_course.students)
enroll_alice_python.execute()

caretaker.save(python_course.students)
enroll_bob_python.execute()

caretaker.save(java_course.students)
enroll_charlie_java.execute()

# Update course content (Observer pattern)
python_course.update_course_content("New OOP Module added")
java_course.update_course_content("Introduction to Java released")

# Drop a student
caretaker.save(python_course.students)
drop_alice_python.execute()

python_course.update_course_content("Assignment 1 released")

# Undo last action
previous_state = caretaker.undo()
if previous_state is not None:
    python_course.students = previous_state
    print("\nLast action undone.")
    python_course.update_course_content("Reverted to previous student list")
