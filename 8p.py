import time
import matplotlib.pyplot as plt

# binary search function
def binarySearch(a, key):
    low = 0
    high = len(a) -1

    while low <= high:
        mid = (low + high)

        if a[mid] == key:
            return mid
        elif a[mid] < key:
            low = mid + 1
        else:
            high = mid - 1
    return -1
# main
sizes = [100,200,300,400,500,600,700,800,900,1000]
times = []

for n in sizes:
    arr = list(range(n))
    key = n - 1

    start = time.time()
    binarySearch(arr, key)
    end = time.time()

    times.append(end - start)

# plot
plt.plot(sizes,times,marker='o')
plt.xlabel("input size")
plt.ylabel("Time taken")
plt.title("binarySearch time complexity")
plt.show()
