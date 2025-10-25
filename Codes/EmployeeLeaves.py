class Employeesal:
    def readvalues(self,a,b,c):
        self.monthsal=a
        self.leaves=b
        self.days=c
    def calculatedaysal(self):
        self.daysal=self.monthsal/self.days
    def calculateLeavesAmt(self):
        self.LeavAmt=self.leaves*self.daysal
    def calculatemonthsal(self):
        self.newmonsal=self.monthsal-self.LeavAmt
    def displayResult(self):
        print("Perday sal is:",self.daysal)
        print("LeavesAmount is:",self.LeavAmt)
        print("Monthly salary is:",self.newmonsal)
r=Employeesal()
r.readvalues(30000,6,30)
r.calculatedaysal()
r.calculateLeavesAmt()
r.calculatemonthsal()
r.displayResult()