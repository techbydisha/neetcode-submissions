class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        bestCost = [0] * (n+1)

        for i in range(2, n+1):
            bestCost[i] = min(bestCost[i-2]+cost[i-2],bestCost[i-1]+cost[i-1])

        return bestCost[n]