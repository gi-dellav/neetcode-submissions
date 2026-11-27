class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mapping = {}
        for x in nums:
            if x in mapping.keys():
                mapping[x] += 1
            else:
                mapping[x] = 1

        sorted_res = {k: v for k, v in sorted(mapping.items(), key=lambda item: item[1])}
        val_res = list(sorted_res.keys())
        val_res.reverse()

        return val_res[:k]
        