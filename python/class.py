class demo:

    def __init__(self, name, age):
        print("con")
        self.name = name
        self.age = age

    def show_name(self):
        print("name is", self.name)


obj1 = demo("Alice", 25)
obj2 = demo("Bob", 30)

obj1.show_name()
obj2.show_name()