#find unique element
import numpy as np

arr = np.array([1,1,1,2,3,4,5,6,7])

x = np.unique(arr)

print(x)

#finding unique both array
import numpy as np

arr1 = np.array([1,2,3,4])
arr2 = np.array([3,4,5,6])

newarr = np.union1d(arr1,arr2)

print(newarr)