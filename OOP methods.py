class student:
    def __init__(self,name,marks):
        self.name= name
        self.marks= marks 
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
    def AddBonus(self, bonus):
        self.marks = self.marks+ bonus
    def ispass(self):
        return self.marks >=40
s1= student("rahim",70)
s2= student("karim",80)
s2.display()
s1.AddBonus(10)
s1.display()
print("passed:", s1.ispass())
