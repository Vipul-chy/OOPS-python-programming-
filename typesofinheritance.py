#  MUltilevel inheritance

class employee:
    start_time="9am"
    end_time="6pm"

class adminstaff(employee):
    def __init__(self,role):
     self.role=role

class Accountant(adminstaff):
    def __init__(self,salary,role):
        super().__init__(role)
        self.salary = salary

acc1=Accountant(25_00000,"ca")
print(acc1.role,acc1.salary,acc1.start_time,acc1.end_time) 


# Multiple inheritance

class teacher:
    def __init__(self,salary):
        self.salary=salary

class student:
    def __init__(self,gpa):
        self.gpa=gpa

class technicalassistant(teacher,student):
    def __init__(self,salary,gpa,name):
        super().__init__(salary)
        student.__init__(self,gpa)
        self.name=name

ta1=technicalassistant(1500000,9.3,"shradha")
print(ta1.name,ta1.gpa,ta1.salary)        




