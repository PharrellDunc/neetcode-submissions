class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        previous = 0
        current = 0

        for i in range(2, len(cost) + 1):
            temp = min(previous + cost[i-2], current + cost[i-1])
            previous = current
            current = temp

        return current
        