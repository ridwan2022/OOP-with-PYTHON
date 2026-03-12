class student:
    def __init__(self,name,id):
        #protected name private id
        self._name = name
        self.__id = id
    def get_id(self):
        return self.__id
    def set_id(self, new_id):
        self.__id = new_id
#in java access modifier private public protected keyword was there but in python there is no such type keyword
#private variables cannot be printed or changed from outside without getter or setter method
#accessor or mutator is the equivalent name of getter and setter
s1 = student('bari','101')
print(s1._name)
s1.set_id('103')
print(s1.get_id())
print(s1._student__id)