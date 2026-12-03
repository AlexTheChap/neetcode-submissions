class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            count[n] = count.get(n,0) + 1 # inserts in hashtable : value;n_times
        
        for n, c in count.items(): # inserts from hashtable : index=n_times; value = chars
            freq[c].append(n)

        answer = []
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                answer.append(n)
                if len(answer) == k:
                    return answer

            
        