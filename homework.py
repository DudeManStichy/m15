import numpy as np

data_type = [('name', 'S15'),('class', int),('height', float)]
student_info = [('James', 5, 48.5), ('Neil', 6, 52.5),('Paul', 5, 42.10),('Pit', 5, 40.11)]

#create a structured array

students = np.array(student_info, dtype=data_type)
print("Original array:")
print()
print(students)
print()
print("Sort by class")
print()
print(np.sort(students, order='class'))

