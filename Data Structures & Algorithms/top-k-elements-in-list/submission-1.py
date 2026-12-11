class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        ordered = sorted(freq, key=freq.get, reverse=True)
        return ordered[0:k]