class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        if not intervals:
            return 0
        
        count=0
        intervals.sort(key=lambda x: x[1])

        last_end = intervals[0][1]

        for i in range(1, len(intervals)):
            start = intervals[i][0]
            end = intervals[i][1]

            if start < last_end: 
                count+=1
            else:
                last_end = end
        
        return count