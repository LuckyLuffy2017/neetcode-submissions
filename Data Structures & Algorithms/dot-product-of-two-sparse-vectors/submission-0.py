class SparseVector:
    def __init__(self, nums: List[int]):
        self._indexMapping = {}
        for i in range(len(nums)):
            if nums[i] != 0:
                self._indexMapping[i] = nums[i]

    # Return the dotProduct of two sparse vectors
    def dotProduct(self, vec: 'SparseVector') -> int:
        res = 0
        for index, value in self._indexMapping.items():
            if index in vec._indexMapping:
                res += vec._indexMapping[index] * value
        return res

# Your SparseVector object will be instantiated and called as such:
# v1 = SparseVector(nums1)
# v2 = SparseVector(nums2)
# ans = v1.dotProduct(v2)
