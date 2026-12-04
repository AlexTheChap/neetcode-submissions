class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        table_L = [1] * len(nums) 
        table_R = [1] * len(nums)
        answer = [] * len(nums)
        for i in range(len(nums) - 1):
            j = len(nums) - 1 - i
            table_L[i+1] = nums[i] * table_L[i]
            table_R[j-1] = nums[j] * table_R[j]
        for l, r in zip(table_L, table_R):
            answer.append(l*r)
        return answer
            