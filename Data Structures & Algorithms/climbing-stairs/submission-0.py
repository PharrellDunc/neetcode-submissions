class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 3:
            return n

        previous = 1
        current = 2

        for i in range(3, n + 1):
            temp = previous + current
            previous = current
            current = temp
        
        return current