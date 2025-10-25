class Attendance:
    def readvalues(self,a,b):
        self.present=a
        self.total=b
    def calculate(self):
        self.calculate=(self.present/self.total)*100
    def displayResult(self):
        print("attendance percentage is:",self.calculate)
t=Attendance()
t.readvalues(50,100)
t.calculate()
t.displayResult()