class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        add=0
        valid=True
        for word in text.split():
            valid=True
            for ch in word:
                if ch in brokenLetters:
                    valid=False
            if valid==True:
                add+=1
        return add