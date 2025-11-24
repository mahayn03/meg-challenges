def is_palindrome(word):
    length = len(word)
    for i in range(0, length // 2 ):
        if word[i] != word[length - i - 1]:
            return False
    return True 

is_palindrome("racecar")
print(is_palindrome("racecar"))