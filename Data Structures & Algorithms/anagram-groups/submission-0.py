class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash = defaultdict(list)
        for word in strs:
            freq_key = [0] * 26
            for char in word:
                freq_key[ord(char) - ord('a')] += 1
            hash[tuple(freq_key)].append(word)
        return list(hash.values())
        
        