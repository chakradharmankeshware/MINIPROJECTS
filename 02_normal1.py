class Student:
  def __init__(self,name,roll_no,marks):
    self.name=name
    self.roll_no=roll_no
    self.marks=marks
  def display(self):
    print("---------------------------")
    print("name:",self.name)
    print("Roll number:",self.roll_no)
    print("marks:",self.marks)

    print("---------------------------")
#store student record
students=[]
#add student
def add_student():
  print("\n---add student---")
  name=input("enter a student name:")
  roll_no=int(input("enter a srudent roll number:"))
  marks=int(input("enter a student marks:")) 

       #check for duplicate roll nu
  for s in students:
     if s.roll_no == roll_no:
         print("roll number already exit!")
         return
  student=Student(name,roll_no,marks)
  students.append(student)
  print("student added succesfully!")

#view all students
def view_students():
  print("\n---all student records---")
  roll_no=int(input("enter a roll number:"))
  for student in students:
      if student.roll_no==roll_no:
        print("student found!")
        student.display()
        return
      
      print("student not found")
#search student
def search_student():    
  print("\n---search student---")
  roll_no=int(input("enter a roll number:"))
  for student in students:
    if student.roll_no==roll_no:
      print("student found!")
      student.display()
      return
    
    print("student not found")

#update student
def update_student():
     print("\n---update student---")
     roll_no=int(input("enter a student roll no:"))
     for student in students:
       if student.roll_no==roll_no:
         print("enter new detail")
         student.name=input("enter a new name")
         student.marks=float(input("enter new marks:"))
         print("--student updated succesfully--!")
         return
     print("student not found")  
#delet student
def delete_student():
    print("\n---delete student---")             
    roll_no=int(input("enter a roll no:"))
    for student in students:
      if student.roll_no==roll_no:
        students.remove(student)  
        print("student removed successfully:")
        return
    print("student not found")
#calculate grade
def calculate_grade():
      print("\n---calculate grade---")  
      roll_no=int(input("enter a roll number:"))
      for student in students:
        if student.roll_no==roll_no:
          marks = student.marks
          if marks>=90:
            grade="A"
          elif marks>=75:
            grade="B" 
          elif marks>=60:
            grade="C"
          elif marks>=35:
            grade="pass"
          else:
           grade="fail"

          print("students name:",student.name)
          print("marks:",marks)
          print("Grade:",grade)
          return
      print("student not found!")
while True:
  print("\n=================================")
  print("STUDENT MANAGEMENT SYSTEM")
  print("\n=================================")
  print("1.add student")
  print("2.view students")
  print("3.search student")
  print("4.update student")
  print("5.delete student")
  print("6.calculate grade")
  print("7.Exit")
  choice=input("\n enter your choice:").strip()

  if choice=="1":
   add_student()

  elif choice=="2":
    view_students()
      
  elif choice=="3":
    search_student()
      
  elif choice=="4":
    update_student()
      
  elif choice=="5":
    delete_student()
      
  elif choice=="6":
    calculate_grade()
    
  elif choice=="7":
         print("thankyou for using Student management system!")
         break

  else:
     print("invalid choice!please try again")
     