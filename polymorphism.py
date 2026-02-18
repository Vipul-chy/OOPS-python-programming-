class employee:
    def get_designation(self):
        print("designation=Employee")

class Teacher(employee):
    def get_designation(self):
        print("designation=Teacher")


t1=Teacher()
t1.get_designation()


