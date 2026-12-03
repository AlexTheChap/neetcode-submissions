class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        answer = [0] * k

        for n in nums:
            freq[n] = freq.get(n,0) + 1
            if n not in answer:
                for i in range(k):
                    if freq[n] > freq.get(answer[i], 0):
                        answer[i] = n
                        break
        return answer

            
        