class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}

        for n in nums:
            if hashmap.get(n):
                hashmap[n] += 1
            else:
                hashmap[n] = 1

        return sorted(hashmap, key=hashmap.get, reverse=True)[:k]