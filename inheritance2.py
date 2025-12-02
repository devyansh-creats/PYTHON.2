class Employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id
    def showDetails(self):
        print(f"The id of the employee {self.name} is {self.id}")
class Programmer(Employee):
    def showLanguage(self):
        print("The default language is Python")




e1 =Programmer("Rohan Das",61504)
e1.showDetails()
e1.showLanguage() 
      
e2 =Programmer("Yamuna Das",61505)
e2.showDetails()  
e2.showLanguage()      
e3 =Programmer("Vijay Das",61506)
e3.showDetails()       
e3.showLanguage()
e4 = Programmer("Ram Das",61507)
e4.showDetails() 
e4.showLanguage()      
e5 = Programmer("Kabir Das",61508)
e5.showDetails() 
e5.showLanguage()      