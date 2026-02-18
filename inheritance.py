class employee:
    start_time="9am"
    end_time="5pm"
class teacher(employee):
    def __init__(self,subject):
     self.subject=subject

class Admin(employee):
    def __init__(self,role):
        self.role=role


t1=teacher("math")
staff1=Admin("manager")

print(t1.subject,t1.start_time,t1.end_time)
print(staff1.role,staff1.start_time,staff1.end_time)


