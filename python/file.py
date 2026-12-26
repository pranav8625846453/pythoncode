file = open("data.txt", "a+")

red = file.write("hello world")

file.seek(0)

red2 = file.read()

print(red2)

file.close()