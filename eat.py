import array as arr

array_num = arr.array('i',[1, 3, 4, 5, 6, 8, 3, 4, 3])
print("Original array:"+str(array_num))

print("number of occurence of the number 3 in the said array:"+str(array_num.count(3)))

array_num.reverse()
print("Reserve the order os the items:")
print(str(array_num))