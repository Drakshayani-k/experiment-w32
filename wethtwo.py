#24331A05D4
#Numpy-1d
import numpy as np
data=np.array([1,78,2,53,33])
print("Original data:",data)
print("First element is:",data[0])
print("Last element is:",data[-1])
print("Elements from index 1 to 3(slicing):",data[1:4])
print("Minimum value:",np.min(data))
print("Maximum value:",np.max(data))
print("Sum of elements is:",np.sum(data))
print("Mean:",np.mean(data))
print("Standard Deviation:",np.std(data))