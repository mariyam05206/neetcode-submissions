class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}

        for num in nums:
            if num in frequency:
                frequency[num]= frequency[num]+1

            else:
                frequency[num]= 1 

        sorted_freq =sorted(frequency.items(), key = lambda x: x[1], reverse = True)
        return [num for num , count in sorted_freq [:k]]
        