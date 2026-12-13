class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        result = []
        for i in accounts:
            total = 0
            for j in i:
                total = total + j
            result.append(total)
        return max(result)
