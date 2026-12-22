class School:
    def __init__(self):
        self.students = {}
        self.status = []
        self.temp_student = set()
        self._roster = []

    def add_student(self, name, grade):
        if grade not in self.students:
            self.students[grade] = []
        if name not in self.temp_student: 
            self.students[grade].append(name)
            self.status.append(True)
        else:
            self.status.append(False)

        for names in self.students.values():
            for name in names:
                self.temp_student.add(name)    

        self.students = {grade: sorted(self.students[grade]) for grade in sorted(self.students)}
                       

    def roster(self):
        for students in self.students.values():
            for student in students:
                self._roster.append(student)
        return self._roster
            

    def grade(self, grade_number):
        return [student for student in self.students.get(grade_number, {})]

    def added(self):
        return self.status
