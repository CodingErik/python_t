# Given an array of strings strs, group the anagrams together. You can return the answer in any order.

# Example 1:

# Input: strs = ["eat","tea","tan","ate","nat","bat"]

# Output: [["bat"],["nat","tan"],["ate","eat","tea"]]


# Input: strs = [""] # Output: [[""]]
# Input: strs = ["a"] # Output: [["a"]]


from typing import List, Dict
from collections import defaultdict

def groupAnagrams(strs: List[str]) -> List[List[str]]:
    anagram_map = defaultdict(list)
    
    for word in strs:
        sorted_word = "".join(sorted(word))
        anagram_map[sorted_word].append(word)

    print(f'anagram_map.values(): {anagram_map.values()}')
        
    return list(anagram_map.values())
    
anagrams = groupAnagrams(["eat","tea","tan","ate","nat","bat"])






#### another way to do it that I did not type

from typing import List
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = defaultdict(list)

        for word in strs:
            # Count letters a-z
            count = [0] * 26
            for ch in word:
                count[ord(ch) - ord('a')] += 1
            
            # Convert count list to tuple so it can be a dict key
            key = tuple(count)
            anagram_map[key].append(word)

        return list(anagram_map.values())

# Example usage
strs = ["eat","tea","tan","ate","nat","bat"]
sol = Solution()
print(sol.groupAnagrams(strs))
# Output: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]




###################################################################################################################
###################################################################################################################
###################################################################################################################
###################################################################################################################
###################################################################################################################
###################################################################################################################


from collections import defaultdict 
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = defaultdict(list)
        for word in strs:
            sorted_word = "".join(sorted(word))
            anagram_map[sorted_word].append(word)
            
        return list(anagram_map.values())
    
    
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = []
        anagram_map = {}
        for w in strs:
            sorted_word = sorted(w)
            key = "".join(sorted_word)
            if key not in anagram_map:
                anagram_map[key] = [w]
            else:
                anagram_map[key].append(w)
        for v in anagram_map.values():
            anagrams.append(v)
        return anagrams

