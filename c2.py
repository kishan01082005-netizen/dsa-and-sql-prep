def subarraySumTriplets(arr, N):
    count=0
    for i in range(len(arr)-2):
        if arr[i]+arr[i+2]==arr[i+1]:
            count+=1
    return count
arr = [1, 2, 1, 3, 5, 2, 4, 2]
N = 8

print(subarraySumTriplets(arr, N))   