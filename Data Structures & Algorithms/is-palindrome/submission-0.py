class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = ""
        for ch in s:
            if ch.isalnum():
                word = word + ch.lower()
        reversed_word = word[::-1]
        return word == reversed_word