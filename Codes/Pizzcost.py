class Pizzacost:
    def Pizzacost(self,a,b):
        self.pizzacost=a
        self.quantity=b
    def BillAmount(self):
        self.BillAmt=self.pizzacost*self.quantity
    def displayResult(self):
        print("Result is:",self.BillAmt)
e=Pizzacost()
e.Pizzacost(300,5)
e.BillAmount()
e.displayResult()