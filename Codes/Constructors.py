# class Emp():
#     def __init__(self):
#         print("Hai")
#     def __init__(self,a,b):
#         print("Hello")
# e1=Emp()

# class Employee():
#     def __init__(self):
#         print("Hello")
#     def __init__(self):
#         print("Hai")
# e2=Employee()

# class fat():
#     def __init__(self):
#         self.a=10
#         self.b=20
#         c=self.a+self.b
#         print(c)
# t=fat()

# a=10
# b=20
# class RBI:
#     def show(self,a,b):
#         self.a=a
#         self.b=b
#     def display(self):
#         self.c=self.a+self.b
#         print(self.c)
# b1=RBI()
# b1.show(a,b)
# b1.display()

# class Dad():
#     def __init__(self):
#         self.a=10
#         self.b=20
#         c=self.a+self.b
#         print(c)
#     def show(self,a,b):
#         c=a-b
#         print(c)
# a=9
# b=99
# r=Dad()
# r.show(a,b)

# class Hat:
#     def __init__(self):
#         self.a=10
#         self.b=20
#         c=self.a+self.b
#         print(c)
#     def show(self,a,b):
#         self.a=30
#         self.b=b
#         c=self.a+b
#         print(c)
# a=9
# b=99
# f=Hat()
# f.show(a,b)

# class Gagan():
#     def __init__(self):
#         a=99
#         print(a)
#     def display(self,p,q):
#         self.p=p
#         self.q=q
#         print(p+q)
# f=Gagan()
# f.display(99,98)

# class Test:
#     def __init__(self):
#         self.a=100
#     def display(self):
#         print(self.a)
# c1=Test()
# c2=Test()
# c1.display()
# c2.display()

# class Show:
#     def show(self):
#         print("hai")
# class display(Show):
#     def display(self):
#         print("Heloo")
# d1=display()
# d1.show()
# d1.display()

# class Show:
#     def show(self):
#         print("hai")
# class Print(Show):
#     def show(self):
#         print("Hello")
# t1=Print()
# t1.show()

# class Show:
#     def show(self):
#         print("Hai")
# class Print(Show):
#     def show(self):
#         super().show()
#         print("Hello")
# e=Print()
# e.show()

# class Show:
#     def show(self):
#         print("Hi")
# class gagan(Show):
#     def display(self):
#         print("hello")
# t1=gagan()
# t1.show()
# t1.display()

# class Show:
#     def show(self):
#         print("Hi")
# class display(Show):
#     def show(self):
#         super().show()
#         print("Hello")
# t1=display()
# t1.show()

class google:
    def show(self):
        print("Google")
class yahoo(google):
    def display(self):
        print("yahoo")
class Mozilla(yahoo):
    def register(self):
        print("Mozilla")
t1=Mozilla()
t1.show()
t1.display()
t1.register()

# class Google:
#     def Hr(self):
#         self.a=2
#         print(self.a)
# class Yahoo(Google):
#     def Developer(self):
#         self.b=4
#         print(self.b)
# class Mozilla(Yahoo,Google):
#     def __init__(self):
#         c=self.a+self.b
#         print(c)
# d1=Mozilla()
# d1.Hr()
# d1.Developer()

class Google:
    def Hr(self):
        self.a=2
        print(self.a)
class Yahoo(Google):
    def Developer(self):
        super().Hr()
        self.b=4
        print(self.b)
class mozilla(Yahoo):
    def __init__(self):
        super().Developer()
        c=self.a+self.b
        print(c)
d1=mozilla()

# class Google:
#     def Hr(self):
#         a=2
#         print(a)
# class Yahoo(Google):
#     def Developer(self):
#         super().Hr()
#         b=4
#         print(b)
# class Mozilla(Yahoo):
#     def __init__(self):
#         super().Developer()
#         c=a+b
#         print(c)
# t1=Mozilla()
# t1.Hr()
# t1.Developer()

# class Google:
#     def Hr(self):
#         self.a=2
#         print(self.a)
# class Yahoo(Google):
#     super().Hr()
#     def Developer(self):
#         self.b=4
#         print(self.b)
# class Mozilla(Yahoo):
#     super().Developer()
#     def __init__(self):
#         c=self.a+self.b
#         print(c)
# e1=Mozilla()

class Google:
    def show(self):
        print("Google")
class Yahho(Google):
    def display(self):
        print("Yahoo")
class mozilaa(Yahho,Google):
    def register(self):
        print("Mozilla")
d1=mozilaa()
d1.show()
d1.display()
d1.register()

# class SBI:
#     def show(self):
#         print("Services from SBI")
# class creditcard(SBI):
#     def show(self):
#         print("Services from credit")
# class ATM(creditcard):
#     def show(self):
#         print("Services from ATM")
# c1=ATM()
# c1.show()


# class SBI:
#     def show(self):
#         print("Services from SBI")
# class creditcard(SBI):
#     def show(self):
#         super().show()
#         print("Services from credit")
# class ATM(creditcard,SBI):
#     def show(self):
#         super().show()
#         print("Services from ATM")
# c1=ATM()
# c1.show()

# class SBI:
#     def __init__(self):
#         print("Services from SBI")
# class creditcard(SBI):
#     def __init__(self):
#         print("Services from credit")
# class ATM(creditcard,SBI):
#     def __init__(self):
#         print("Services from ATM")
# c1=ATM()

class RBI:
    def __init__(self):
        self.a=2
        print(self.a)
class SBI(RBI):
    def s_show(self):
        self.b=self.a+10
        print(self.b)
class credits:
    def c_show(self):
        c=self.a+self.b
        print(c)
        self.c=c
class ATM(SBI,credits):
    def show(self):
        print(self.c)
t1=ATM()
t1.s_show()
t1.c_show()
t1.show()



# class RBI:
#     def __init__(self):
#         self.a=2
#         return self.a
# class SBI(RBI):
#     def s_show(self):
#         self.b=self.a+10
#         print(self.b)
# class credits:
#     def c_show(self):
#         c=self.a+self.b
#         print(c)
#         self.c=c
# class ATM(credits):
#     def show(self):
#         print(self.c)
# t1=ATM()
# t1.s_show()
# t1.c_show()
# t1.show()


