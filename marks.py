 
marks_data = {}

def add_marks(roll, marks):
    marks_data[roll] = marks

def calculate_average(marks):
    return sum(marks) / len(marks)
