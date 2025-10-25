class Conversion:
    def getamt(self,a):
        self.rupee=a
    def calculate(self):
        self.calculate=self.rupee/80.9
    def display(self):
        print("total is:",self.calculate)
t=Conversion()
t.getamt(90)
t.calculate()
t.display()
