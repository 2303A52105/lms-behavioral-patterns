class Student:
    def __init__(self, name):
        self.name = name

    def update(self, course_name, message):
        print(f"{self.name} received update from {course_name}: {message}")
