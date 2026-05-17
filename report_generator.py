student = str(input("Enter student's name: "))
backend= int(input("Enter marks for Backend: "))
frontend= int(input("Enter marks for Frontend: "))
design = int(input("Enter marks for Design: "))

def average_calculation(backend,frontend,design):
    sum= backend + frontend + design
    average = sum/3
    return average

result = average_calculation(backend,frontend, design)
print(result)

def average_grade(average):
    if average >= 80:
        return "A"   
    elif average >=70:
        return "B"
    elif average >=60 :
        return "C"  
    elif average >=50:
       return "D"      
    else:
       return "E"  




grade=average_grade(result)
print(grade)

def student_report(student,backend,frontend,design,result,grade):
    report= {
        "name": student,
        "Backend": backend,
        "Frontend": frontend,
        "Design": design,
        "Average": result,
        "Grade": grade
    }
    return report

report=student_report(student,backend,frontend,design,result,grade)
print(report)