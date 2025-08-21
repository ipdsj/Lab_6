class Time:
    def __init__(self,hour,minute,second):
        self.hour=hour
        self.minute=minute
        self.second=second
    def __eq__(self,other):
        return self.hour==other.hour and self.minute==other.minute and self.second==other.second
    def __str__(self):
        return f"({self.hour},{self.minute},{self.second})"
t1=Time(12,43,55)
t2=Time(12,43,55)
print(f"t1: {t1}")
print(f"t2: {t2}")
foo=t1==t2
print("t1==t2:",foo)
print(f"t1==t2:",t1.__eq__(t2))