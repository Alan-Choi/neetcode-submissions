class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) <= 1:
            return [strs]

        def countLetters(word):
            letterCount = [0 for _ in range(26)]
            for char in word:
                letterCount[ord(char) - 97] += 1
            return letterCount

        hashmap = {}
        for word in strs:
            letterCount = countLetters(word)
            if (hashmap.get(str(letterCount))):
                hashmap[str(letterCount)].append(word)
            else:
                hashmap[str(countLetters(word))] = [word]
        
        return list(hashmap.values())