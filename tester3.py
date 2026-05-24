class event:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def info1(self):
        print(f'{self.a} is a {self.b}')
    def data(self):
        print('This is confidential')
obj1=event('harry','boy')
obj1.info1()

class cls(event):
    def __init__(self,cost,car,a,b:str,evt):
        self.evt=evt
        super().__init__(a,b)
        self.cost=cost
        self.car=car
    def info2(self,evt):
        print(f'{self.car} price is  {self.cost} and this is final data {self.a} and {self.b}')
        # super().info1()
        evt()
def hel():
    print('Hello')
obj2=cls('porche','120k','aj','k',hel)
obj2.info2(hel)

















