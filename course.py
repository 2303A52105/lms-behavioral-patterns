class Course:
    def __init__(self, title):
        self.title = title
        self.students = []

    def attach(self, student):
        if student not in self.students:
            self.students.append(student)

    def detach(self, student):
        if student in self.students:
            self.students.remove(student)

    def notify(self, message):
        for student in self.students:
            student.update(self.title, message)

    def update_course_content(self, message):
        print(f"\nCourse {self.title} updated: {message}")
        self.notify(message)
