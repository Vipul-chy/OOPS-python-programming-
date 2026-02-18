class employee:
    start_time="9am"
    end_time="5pm"

    def change_time(self,new_end_time):
       self.end_time = new_end_time  

class Teacher(employee):
    def __init__(self,subject):
        self.subject=subject

class admin(employee):
    def __init__(self,role):
     self.role=role

t1=Teacher("data science") 
staff1=admin("manager") 
t1.change_time("6pm") 

print(t1.subject,t1.start_time,t1.end_time)
print(staff1.role,staff1.start_time,staff1.end_time)
