class EMI:
    def getvalues(self,a,b,c):
        self.loanamt=a
        self.roi=b
        self.duration=c
    def calculateinterest(self):
        self.interest=self.loanamt*self.roi*self.duration/100
    def calculateFinal(self):
        self.final=self.interest+self.loanamt
    def calculateEmi(self):
        self.emi=self.final*12
    def displayResult(self):
        print("Interest amount is:",self.interest)
        print("Final amount is:",self.final)
        print("EMI is:",self.emi)
g=EMI()
g.getvalues(30000.0,8,12.5)
g.calculateinterest()
g.calculateFinal()
g.calculateEmi()
g.displayResult()

