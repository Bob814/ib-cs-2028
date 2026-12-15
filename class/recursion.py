
def is_palindrome(s):
    """
    Palindrome:
    radar, rotor, pop, "Was it a car or a cat I saw"

    Args:
        s (_type_): _description_

    Returns:
        _type_: _description_
    """
    if len(s) <= 1:
        return True

    if s[0] != s[-1]:
        return False

    return is_palindrome(s[1:-1])


###

def gcd(a, b):
    if b == 0:
        return a

    return gcd(b, a % b)


###

def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


###

def binary_strings(n, prefix=""):
    if n == 0:
        print(prefix)
        return

    binary_strings(n - 1, prefix + "0")
    binary_strings(n - 1, prefix + "1")


binary_strings(3)
