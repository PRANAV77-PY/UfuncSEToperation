#intersection
import numpy as np

arr1 = np.array([1,2,3,4])
arr2 = np.array([3,4,5,6])

newarr1 = np.intersect1d(arr1,arr2,assume_unique=True)

print(newarr1)

#finding difference
import numpy as np

arr1 = np.array([1,2,3,4])
arr2 = np.array([3,4,5,6])

y = np.setdiff1d(arr1,arr2,assume_unique = True)

print(y)

#finding Symmetricdifference
import numpy as np

arr1 = np.array([1,2,3,4])
arr2 = np.array([3,4,5,6])

x = np.setxor1d(arr1,arr2,assume_unique=True)

print(x)