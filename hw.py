class Reversi:
    
    def __init__(self):
        self.x = ' '
        
    def meth1(self):
        self.x = input("Enter a string: ")

    def meth2(self):
        print("The result is: ", self.x[::-1])

obj = Reversi()
obj.meth1()
obj.meth2()