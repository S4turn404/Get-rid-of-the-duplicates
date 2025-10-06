# First, create a dictionary that consists of - id, name, class and subject integration of students. 
# Then, write a program to retrieve unique entries and eliminate the rest.

info = {
"1":{"name": "Vishalini", "class": "9", "subject": ["physics", "biology", "english"]},
"2":{"name" : "Codingal", "class": "10", "subject": ["Algebra", "spanish", "chemistry"]},
"3":{"name" : "Codingal", "class": "10", "subject": ["Algebra", "spanish", "chemistry"]},
"4":{"name" : "Codingal", "class": "10", "subject": ["Algebra", "spanish", "chemistry"]}
}

unique_students=[]
unique_info={}

for key,value in info.items():
    if value not in unique_students:
        unique_students.append(value)
print(unique_students)
        
    
