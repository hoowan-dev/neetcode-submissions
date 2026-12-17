class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groupMap = {} # sortedStr : [ anagrams, ... ]

        for s in strs:
            sortedStr = "".join(sorted(s))

            if sortedStr in groupMap:
                groupMap[sortedStr].append(s)
            else:
                groupMap[sortedStr] = [ s ]

        return list(groupMap.values())