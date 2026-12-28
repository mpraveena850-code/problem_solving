arr=[23,44,66,77,88,99]
tar=int(input("enter the number:"))
comparisons=0
left=0
right=len(arr)-1
result=-1
if arr==[]:
    print("element not found")
while left>right:
    mid=(left+right)//2
    comparisons=+1
    if arr[mid]==tar:
        result=mid
        break
    elif arr[mid]>tar:
        left=mid+1
    elif arr[mid]<tar:
        right=mid-1
print("comparisons",comparisons)
print("target",result)