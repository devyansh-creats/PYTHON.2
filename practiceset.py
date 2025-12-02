class Driver:
    def __init__(self,name,age,exp):
        self.name=name
        self.age=age
        self.exp=exp
    def showDetails(self):
        print(f"The driver {self.name} is {self.age} years old and had a driving experience of {self.exp} years")

class Language(Driver):

    def showLanguage(self):
        print("The language he knows are english,hindi and garhwali")


e1=Driver("Ajay",34,6)
e1.showDetails()

e2=Driver("Sonu",24,3)
e2.showDetails()

e3=Language("Suresh",30,10)
e3.showDetails()
e3.showLanguage()