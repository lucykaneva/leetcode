class Solution:
    def getKey(self, str):
        count_arr = [0]*26
        for char in str:
            count_arr[ord(char)-ord('a')]+=1
        return tuple(count_arr)

    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        map_anagrams = {}
        for str_curr in strs:
            curr_key =  self.getKey(str_curr)
            if curr_key not in map_anagrams:
                map_anagrams[curr_key] = []
            map_anagrams[curr_key].append(str_curr)
        return list(map_anagrams.values())