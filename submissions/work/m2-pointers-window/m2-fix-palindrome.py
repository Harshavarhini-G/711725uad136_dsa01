def is_palindrome(word):
    left, right = 0, len(word) - 1
    while left < right:
        if word[left] == word[right]:
            return True
        left += 1
        right -= 1
    return False


print(is_palindrome("Racecar"))
print(is_palindrome("Python"))
