class Solution:
    def trap(self, height: List[int]) -> int:
        MAX_HEIGHT = 20001
        minL = [0] * len(height)
        minR = [0] * len(height)

        maxLSoFar, maxRSoFar = 0, 0
        for i in range(1, len(height)):
            minL[i] = max(maxLSoFar, height[i - 1])
            minR[len(height) - i - 1] = max(maxRSoFar, height[len(height) - i])

            maxLSoFar = max(minL[i], maxLSoFar)
            maxRSoFar = max(minR[len(height) - i - 1], maxRSoFar)

        area = 0
        for i in range(len(height)):
            contained = min(minL[i], minR[i]) - height[i]
            if contained > 0:
                area += contained

        return area
