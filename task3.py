class Student:
    def __init__(self, name):
        self.name = name
        self.courses = {}

    def add_course(self, course, score):
        self.courses[course] = score

    def has_debts(self, passing_scores):
        for course, score in self.courses.items():
            if course in passing_scores and score <= passing_scores[course]:
                return True
        return False


class CourseManager:
    def __init__(self):
        self.students = {}

    def add_student(self, name, course, score):
        if name not in self.students:
            self.students[name] = Student(name)
        self.students[name].add_course(course, score)

    def get_students_without_debts(self, passing_scores):
        result = []
        for student in self.students.values():
            if not student.has_debts(passing_scores):
                result.append(student.name)
        return sorted(result)


students_info = input().strip()
scores_info = input().strip()

passing_scores = {}
for item in scores_info.split(';'):
    if not item.strip():
        continue
    course, score = item.strip().split(',')
    passing_scores[course.strip()] = int(score.strip())

manager = CourseManager()
for record in students_info.split(';'):
    if not record.strip():
        continue
    name, course, score = record.strip().split(',')
    manager.add_student(name.strip(), course.strip(), int(score.strip()))

successful_students = manager.get_students_without_debts(passing_scores)

if successful_students:
    for name in successful_students:
        print(name)
else:
    print("Пусто")