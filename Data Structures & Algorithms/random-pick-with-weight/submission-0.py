class Solution:

    def __init__(self, w: List[int]):
        total = 0
        weightnum = []
        for i in range(len(w)):
            total += w[i]
            weightnum.append(total)
        self.total = total
        self.weightnum = weightnum
        
    def pickIndex(self) -> int:
        ran = random.random() * self.total
        left, right = 0, len(self.weightnum) - 1
        while left < right:
            mid = (left + right)//2
            if self.weightnum[mid] < ran:
                left = mid + 1
            elif self.weightnum[mid] > ran:
                right = mid
        return left
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()