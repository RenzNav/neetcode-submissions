class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # For loop go through strs. if current is not in dictionary as key, add.
        # Check key with current element by sorting current element.
        # Store current anagram keys
        str_keys = {} 
        for s in strs:
            s_list = tuple(sorted(s)) 
            
            # Doesn't exist, add as key
            if s_list not in str_keys:
                str_keys[s_list] = [s]
            # If it does, add as value
            else:
                str_keys[s_list].append(s)

        results = list(str_keys.values())
        return results

