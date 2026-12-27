def two_sum(arr,target):
    n=len(arr)
    for i in range(n):
        for j in range(i+1,n):
            if arr[i]+arr[j]==target:
                return True
    return False
if __name__=="__main__":
    arr=[1,2,3,4,5]
    target=5
    print(two_sum(arr,target))