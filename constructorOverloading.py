class Student:
    def __init__(self,name=None,age=None):
        self.name= name
        self.age= age
    def display(self):
        print("name:",self.name)
        print("age:",self.age)
# Multiple ways to call a constructor
s1= Student()
s2= Student("Rahim")
s3= Student("karim", 20)
s2.display()
s1.display()