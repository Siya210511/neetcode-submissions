class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        copy=sorted(nums)
        for i in range(len(nums)):
            if i>0:
                if copy[i]==copy[i-1]:
                    return True
                
        return False