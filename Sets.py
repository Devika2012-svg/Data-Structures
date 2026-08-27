# sets
my_set = {1, 2, 3}
print(my_set)

# making sets of different datatypes
my_set = {1, 'hello', 1.4, (1, 4, 6)}
print(my_set)
 
# set does not have duplicates
my_set = {1, 2, 5, 5, 6, 9, 2, 10, 24, 23, 188, 5, 190, 188}
print(my_set)

# set from a list
my_set = set([1, 3, 9, 7 ,13])
print(my_set)

# removing
num_set = set([3, 5, 9, 8, 12])
print("The original set: ", num_set)
num_set.pop()
print("After popping the first element: ", num_set)
num_set.add(15)
print("After adding a number: ", num_set)