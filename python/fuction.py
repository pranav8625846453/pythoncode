# # # # def fun(n):
# # # #     print(n)

# # # # fun(2)


# # def fun(*data , **data1):
# #     for i,j in data1.items():
# #         print(i,j)
# #     for i in data:
# #         print(i)
   

# # # fun(1,4)
# # fun(2,1, name="Alice", age=30)

# def fun(a):
#     """doc string"""
#     return a

# w=fun(1)
# print(w)
# print(fun.__doc__)


# def fun():
#     def iner():
#         print("in")
#     return iner()

# print(fun())

# add=lambda a,b:a+b

# w=add(1,2)
# print(w)

# l=[1,2,3]
# a=map(lambda x:x*2,l)
# print(list(a))

# l=[1,2,3,4,5,6]
# a=filter(lambda x:x%2==0,l)
# print(list(a))
# x=10
# def fun():
#     global x
#     x+=x
#     print(x)

# fun()
x=1
def fun():
    global x
    print(x)
    x=10
    

fun()