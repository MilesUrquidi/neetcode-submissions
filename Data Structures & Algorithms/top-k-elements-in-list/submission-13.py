class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        table = [[] for i in range(len(nums) + 1)]
        count = {}

        for i in nums:
            count[i] = count.get(i,0) + 1

        for i,j in count.items():
            table[j].append(i)

        res = []
        for i in range(len(table) -1,-1,-1):
            for i in table[i]:
                res.append(i)
                if len(res) == k:
                    return res      