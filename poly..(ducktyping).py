# constructor overloading
# class Student:
#     #constructor 
#     def __init__(self, name=None, id=None):
#         self._name = name #_name is protected
#         self.__id = id #id is private
    
#     def get_id(self):
#         return self.__id
    
# s1 = Student('bari','23201019')
# print("with 2args")
# print(s1._name)
# print(s1.get_id())

# print("with 1 args")
# s2= Student('Smith')
# print(s2._name)
# print()
# print()

# print(s1._Student__id)

#python shadows first constructor and works on taking second constructor
#by default everything is public in python

#polymorphism means reusability. python have duck 
def driver(car):
    car.drive()


class Toyota:
    def drive(self):
        print("toyota is driven now")

class BMW:
    def drive(self):
        print("BMW is driven now")

class rickshaw:
    pass

corolla = Toyota()
m5 = BMW()
tesla = rickshaw()


driver(corolla)

driver(m5)

#driver(tesla) this will not happen cause no drive function inside rickshaw