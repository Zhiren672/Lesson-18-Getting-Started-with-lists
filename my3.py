L = [1,4,2,7,8,3]
print("Original :",L)

count = 0 
for i in L:
    count += i
    
avg = count/len(L)

print('Sum = ', count)
print("average = ", avg)

L.sort()

print("Smallest element is:", L[0])