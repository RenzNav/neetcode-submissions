class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_dict = dict()
        # for n in nums_set:
        #     # Add values as keys, and 0 instances
        #     nums_dict[n] = 0

        for n in nums:
            # If not existing yet, add key
            if n not in nums_dict:
                nums_dict[n] = 0
            else:
                # If already existing, increment count
                nums_dict[n] += 1

        

        sorted_counts = sorted(nums_dict.items(), key=lambda x: x[1], reverse=True)

        result = []
        for i in range(k):
            result.append(sorted_counts[i][0])

        return result
        
            

        