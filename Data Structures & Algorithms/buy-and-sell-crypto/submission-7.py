class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        bestProfit = 0
        bestBuySoFar = prices[0]

        for i in range(1, len(prices)):
            currPrice = prices[i]
            bestProfit = max(bestProfit, currPrice - bestBuySoFar)
            bestBuySoFar = min(bestBuySoFar, currPrice)
            
        return bestProfit