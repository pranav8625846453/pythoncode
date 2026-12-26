# def out(x):
#     def iner():
#         print("start")
#         x()
#         print("end")
#     return iner()

# def fun():
#     print("in fun")

# ref=out(fun)
# ref()

def out(x):
    def iner():
        print("start")
        x()
        print("end")

    return iner
@out
def fun():
    print("in fun")

fun()
