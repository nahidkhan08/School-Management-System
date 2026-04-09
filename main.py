from classroom import ClassRoom
from person import Student, Teacher
from school import School
from subject import Subject

school=School("ABC", "Dhaka")

# Adding Classroom
eight=ClassRoom("Eight")
nine=ClassRoom("Nine")
ten=ClassRoom("Ten")

school.add_classroom(eight)
school.add_classroom(nine)
school.add_classroom(ten)


# Add student
jack=Student("Jack", eight)
rose=Student("Rose", nine)
robert=Student("Robert", eight)
evan=Student("Evan", ten)

school.student_admission(jack)
school.student_admission(rose)
school.student_admission(robert)
school.student_admission(evan)

# Adding Teacher
abul=Teacher("Abul")
rahim=Teacher("Rahim")
babul=Teacher("Babul")

#Adding Subject
bangla=Subject("Bangla", abul)
english=Subject("English", rahim)
physics=Subject("Physics", babul)
math=Subject("Mathematics", babul)


eight.add_subject(bangla)
eight.add_subject(english)
eight.add_subject(math)

nine.add_subject(bangla)
nine.add_subject(english)
nine.add_subject(physics)
nine.add_subject(math)

ten.add_subject(bangla)
ten.add_subject(english)
ten.add_subject(math)
ten.add_subject(physics)

eight.take_semester_final()
nine.take_semester_final()
ten.take_semester_final()

print(school)