student={
    'name':'Samia',
    'age':24,
    'cg':3.89
}
#print(student)
print(student['name'])
print(student.keys())
print(student.values())
student['bf']='Atik'
print(student)
student.pop('age')
print(student)
for i,j in student.items():
    print(i,j)
print('bf' in student)
print('jamai' in student,end='')