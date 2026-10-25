class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        final = set()
        for i in nums:
            if i in final:
                return True
            final.add(i)
        return False