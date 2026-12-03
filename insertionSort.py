import random; data = [random.randint(0, 1000) for _ in range(100)]
print("unsorted data:", data)

def insertionSort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        keyCheck = i-1
        while keyCheck >= 0 and arr[keyCheck] > key:
            arr[keyCheck +1] = arr[keyCheck]
            keyCheck -= 1
        arr[keyCheck +1] = key
    return arr

print("\nsorted data:" , insertionSort(data))