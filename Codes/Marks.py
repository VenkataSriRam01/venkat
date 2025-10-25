class Student:
    def readvalues(self,a,b,c):
        self.sub1=a
        self.sub2=b
        self.sub3=c
    def calTotal(self):
        self.total=self.sub1+self.sub2+self.sub3
    def calAvg(self):
        self.avg=self.total/3
    def displayResult(self):
        print("Total marks are:",self.total)
        print("Avg marks are:",self.avg)
s=Student()
s.readvalues(60,70,80)
s.calTotal()
s.calAvg()
s.displayResult()