

def greet(fx):
    def mfx():
        print("Good morning")
        fx()
        print("Thanks for using thid function")
    return mfx
@greet

def hello():
    print("Hello world")

    
def add(a,b):
 print(a+b)
hello()