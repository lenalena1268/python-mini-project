def get_marks():
    English = int(input("Enter your mark in English :"))
    Maths = int(input("Enter your mark in Maths:"))
    Science = int(input("Enter your mark in Science:"))
    Social = int(input("Enter your mark in Social:"))
    Computer = int(input("Enter your mark in Computer:"))
    return English,Maths,Science,Social,Computer

English,Maths,Science,Social,Computer = get_marks()

def calculate_total(English,Maths,Science,Social,Computer):
    total = English+Maths+Science+Social+Computer
    return total

total = calculate_total(English,Maths,Science,Social,Computer)

def calculate_average(total):
    average =total/5
    return average
average = calculate_average(total)

def find_grade(average):
    if average <= 100 and average>=90:
        return "A+"
    elif  average>=80:
        return "A"
    elif  average>=70:
        return "B"
    elif  average>=60:
        return "C"
    elif average>=50:
        return "D"
    else:
        return "Fail"
    
grade =find_grade(average)

def display_result(total,average,grade):
    print("Total Marks:",total)
    print("Average:",average)
    print("Grade:",grade)

    if grade=="Fail":
        result = "Fail"
    else:
        result="Pass"
    print("Result is :",result)
display_result(total,average,grade)
    
