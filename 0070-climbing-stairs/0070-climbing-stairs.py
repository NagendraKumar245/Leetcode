class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 1:
            return 1

        n2,n1 = 1, 1
        for i in range(2, n + 1):
            climb = n1 + n2
            n2,n1 = n1,climb

        return n1