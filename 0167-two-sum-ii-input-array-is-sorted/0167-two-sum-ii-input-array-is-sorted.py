class Solution:
    def twoSum(self, arr: list[int], target: int) -> list[int]:
        n=len(arr)
        i,j=0,n-1
        while(i<n):
            s=arr[i]+arr[j]
            if s>target:
                j=j-1
            elif s<target:
                i=i+1
            else:
                return[i+1,j+1]
        