class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        for i in range(1, len(intervals)):
            key = intervals[i]
            j = i - 1

            while j >= 0 and intervals[j][0] > key[0]:
                intervals[j+1] = intervals[j]
                j -= 1

            intervals[j+1] = key

        result = []

        for i in range(len(intervals)):

            if not result or result[-1][1] < intervals[i][0]:
                result.append(intervals[i].copy())

            else:
                result[-1][1] = max(result[-1][1], intervals[i][1])

        return result