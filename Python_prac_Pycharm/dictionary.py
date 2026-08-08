student={
    "name":"Mohamed",
    "age":22,
    "dept":"CSE"
}
print(student)
print(student["name"])
student['name']='Atik'
print(student)
student['Gender']="Male"
print(student)
student['gf']='Samia'
print(student)
del student['gf']
# print(student)
# print('dept' in student)
# for i in student:
#     print(i)
# for i in student:
#     print(student[i])
# print(student.items())s
print(student.keys())
print(student.values())