class Student:
    school = "Saint joseph higher secondary"
    def __init__(self,name=None,age=None):
        self.name= name
        self.age= age
    def display(self):
        print("name:",self.name)
        print("age:",self.age)
        print("School:",self.school)
# Multiple ways to call a constructor
s1= Student()
s2= Student("Rahim")
s3= Student("karim", 20)

s1.display()
# shadowing
s2.school = "Dhaka College"

s2.display()
s3.display()
print()