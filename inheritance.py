class Employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id
    def showDetails(self):
        print(f"The id of the employee {self.name} is {self.id}")

    def showLanguage(self):
        print("The default language is Python")
e1 = Employee("Rohan Das",61504)
e1.showDetails()
      
e2 = Employee("Yamuna Das",61505)
e2.showDetails()  
     
e3 = Employee("Vijay Das",61506)
e3.showDetails()       
e4 = Employee("Ram Das",61507)
e4.showDetails()       
e5 = Employee("Kabir Das",61508)
e5.showDetails()       