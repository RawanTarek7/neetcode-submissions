class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = "".join(c.lower() for c in s if c.isalnum())
        #for ch in s:
        #    if ch.isalnum():
         #       word = word + ch.lower()
        reversed_word = word[::-1]
        return word == reversed_word