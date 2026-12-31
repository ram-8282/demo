class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        mlist = [
            ".-","-...","-.-.","-..",".","..-.","--.","....","..",
            ".---","-.-",".-..","--","-.","---",".--.","--.-",".-.",
            "...","-","..-","...-",".--","-..-","-.--","--.."
        ]
        seen = set()
        for word in words:
            trans = ""
            for i in range(len(word)):
                idx = ord(word[i]) - 97
                trans += mlist[idx]
            seen.add(trans)
        return len(seen)