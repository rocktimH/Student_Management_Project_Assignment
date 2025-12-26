import student  
import marks  
from marks import add_marks          
import attendance as att             
from marks import calculate_average
from report import Report
import utils
import math
import datetime
import random

# Student data
student.add_student(1, "Ritom")
student.add_student(2, "Harsh")
student.add_student(3, "Dhriti")
student.add_student(4, "Nancy")

# Marks
add_marks(1, [80, 85, 90])
add_marks(2, [60, 65, 70])
add_marks(3, [90, 95, 90])
add_marks(4, [75, 78, 85])

# Attendance
att.mark_attendance(1, "Present")
att.mark_attendance(2, "Absent")
att.mark_attendance(3, "Present")
att.mark_attendance(4, "Present")

# Fees
import fees
fees.pay_fee(1, 5000)

# Report
report = Report()

for roll, name in student.get_students().items():
    avg = calculate_average(marks.marks_data[roll])
    grade = utils.grade(avg)
    report.generate(name, avg)
    print("Grade:", grade)
    print()

# Predefined modules usage
print("Random roll number:", random.randint(1, 100))
print("Today:", datetime.date.today())
print("Square root of 16:", math.sqrt(16))


print("Module Name:", student.__name__)
print("Module File:", student.__file__)
print("Module Dictionary:", student.__dict__)
