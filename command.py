from abc import ABC, abstractmethod

# Command Interface
class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

# Receiver
class CourseService:
    def enroll(self, student, course):
        course.attach(student)
        print(f"{student.name} enrolled in {course.title}")

    def drop(self, student, course):
        course.detach(student)
        print(f"{student.name} dropped {course.title}")

# Concrete Commands
class EnrollCommand(Command):
    def __init__(self, receiver, student, course):
        self.receiver = receiver
        self.student = student
        self.course = course

    def execute(self):
        self.receiver.enroll(self.student, self.course)

class DropCommand(Command):
    def __init__(self, receiver, student, course):
        self.receiver = receiver
        self.student = student
        self.course = course

    def execute(self):
        self.receiver.drop(self.student, self.course)
