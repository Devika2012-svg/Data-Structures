import array as arr
#Create anarray
array_num = arr.array('i', [1, 3, 5, 3, 4, 3, 9])

print("Original array: " + str(array_num))

# Count number of occurences
print("Number of occurences of number 3 in the array: " + str(array_num.count(3)))

array_num.reverse()
print("The reverse order of the array: ", str(array_num))