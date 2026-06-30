L = [4, 5, 1, 2, 9, 7, 10, 8]
print("Original List: ", L)

# Variable to store sum
count = 0
for i in L:
    count += 1

# Average:
avg = count/len(L)

print("Sum: ", count)
print("Average: ", avg)

# Sorting the elements]
L.sort()

# Printing first element
print("Smallest element is: ", L[0])

# Printing last element
print("Largest element is: ", L[-1])