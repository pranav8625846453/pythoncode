class A:
    def __init__(self):
        super().__init__()
        print("This is class A")

class B:
    def __init__(self):
        super().__init__
        print("This is class B")

class C(A,B):
    def __init__(self):
        super().__init__()
        print("This is class C")

obj=C()
print(C.__mro__)