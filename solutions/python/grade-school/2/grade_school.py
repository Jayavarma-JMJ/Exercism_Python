class School:
    def __init__(self):
        self.students = {}
        self.status = []
        self.temp_student = set()
        
    def add_student(self, name, grade):
        if name not in self.temp_student: 
            if grade not in self.students:
                self.students[grade] = []
            self.temp_student.add(name)  
            self.students[grade].append(name)
            self.status.append(True)
            self.students = {grade: sorted(self.students[grade]) for grade in sorted(self.students)}
        else:
            self.status.append(False)

    def roster(self):
        return [student for students in self.students.values() for student in students]       

    def grade(self, grade_number):
        return self.students.get(grade_number, [])

    def added(self):
        return self.status
