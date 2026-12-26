# import copy

# l=[1,2,3,4]
# l2=copy.copy(l)

# print(l)
# print(l2)

# l[0]=6
# print(l)
# print(l2)

import copy

l = [[1, 2], [3, 4]]

l2 = copy.deepcopy(l)
print(l)
print(l2)

l[0][0] = 100

print(l)
print(l2)