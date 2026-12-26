
class A:
    def B(self):
        print("D")
class B(A):
    def B(self):

        print("in A")
   
        

class C(A):
    def C(self):
        print("in B")
        

class D(C,B):
    pass

obj = D()
print(D.mro())