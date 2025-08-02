class io():
    def __innit__(self):
        self.a = ""
    def get(self):
        self.a = str(input("Enter an alphabet"))
    def p(self):
        print(self.a.upper())
a = io()
a.get()
a.p()