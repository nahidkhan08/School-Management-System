import random
from school import School

class Person:
    def __init__(self, name):
        self.name=name

class Teacher(Person):
    def __init__(self, name):
        super().__init__(name)
    
    def evaluate_exam(self):
        return random.randint(1,100)
    
class Student(Person):
    def __init__(self, name, classroom):
        super().__init__(name)
        self.classroom=classroom
        self.__id=None
        self.mark={}  # {"Subject_name": Mark}
        self.subject_grade={}  # {"Subject_name": "Subject_grade"}
        self.grade=None

    def final_grade(self):
        sum=0
        for grade in self.subject_grade.values():
            point = School.grade_to_value(grade)
            sum+=point
        if sum==0:
            gpa= 0.00
            self.grade=School.value_to_grade(gpa)
        else:
            gpa = sum / len(self.subject_grade)
            self.grade = School.value_to_grade(gpa)
        return ''
    @property
    def student_id(self):
        return self.__id

    @student_id.setter
    def student_id(self, value):
        self.__id=value