class Myclass:

    __privateVar = 27

    def __privmeth(self):
        print("I am inside the class. Myclass")
    
    def hello(self):
        print("Private variable value: ", Myclass.__privateVar)


obj = Myclass()
obj.hello()
obj.__privmeth()