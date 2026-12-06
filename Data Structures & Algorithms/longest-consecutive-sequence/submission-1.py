class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashset = set(nums) # O(n)?
        answer = 0
        for n in nums:
            if n-1 in hashset:
                continue
            i = n
            count = 0 
            while i in hashset:
                i += 1
                count += 1
            answer = max(answer, count)
        return answer
            

                