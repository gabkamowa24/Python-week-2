# create a blank list
my_list = []

# Append 10, 20, 30, 40.
elements_to_add = [10, 20, 30,40]
my_list.extend(elements_to_add)
print(my_list) #output [10, 20, 30, 40]

# insert 15 at second position
my_list.insert(1, 15)
print(my_list) #output [10, 15, 20, 30, 40]

# extend the list by 50, 60, 70
elements_to_extend = [50, 60, 70]
my_list.extend(elements_to_extend)
print(my_list) #output [10, 15, 20, 30, 40,50,60,70]

# Remove the last element
my_list.pop(7)
print(my_list) #output [10, 15, 20, 30, 40,50,60]

# Sort my_list in ascending order
my_list.sort()
print(my_list) #output [10, 15, 20, 30, 40,50,60]

# Find the index of 30
index =my_list.index(30)
print(index)  # Output: 3